#!/usr/bin/env python3
"""Report drift from committed Mytop Plasma pins using local KDE Git repositories."""

import argparse
import json
import os
from pathlib import Path
import re
import subprocess

VERSION = r"v(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)"
PIN = re.compile(rf"{VERSION} `([0-9a-f]{{12,64}})`")


def git(repo, *args):
    result = subprocess.run(
        ["git", "--no-lazy-fetch", "--no-replace-objects", "-C", str(repo), *args],
        capture_output=True,
        env={**os.environ, "GIT_OPTIONAL_LOCKS": "0"},
        check=False,
    )
    if result.returncode:
        raise ValueError(result.stderr.decode(errors="replace").strip())
    return result.stdout


def pins(manifest):
    seen = set()
    for line in manifest.splitlines():
        if not line.startswith("| `"):
            continue
        component, _, url, pin, *_ = (cell.strip() for cell in line.split("|")[1:-1])
        name = component.strip("`")
        match = PIN.fullmatch(pin)
        if (not re.fullmatch(r"[a-z0-9][a-z0-9-]*", name)
                or url != f"https://invent.kde.org/plasma/{name}"
                or name in seen or match is None):
            raise ValueError(f"Invalid or duplicate component pin for {component}")
        seen.add(name)
        yield name, url, pin.split()[0], tuple(map(int, match.groups()[:3])), match[4]
    if not seen:
        raise ValueError("Manifest contains no component pins")


def manifest_binding(repo, pin, commit):
    """A normal clone keeps subtree parents, not necessarily unreferenced tag objects."""
    matches = git(repo, "rev-parse", f"--disambiguate={pin}").decode().splitlines()
    if not matches:
        return "tag-object-unavailable"
    if len(matches) != 1:
        raise ValueError("Ambiguous manifest pin")
    resolved = git(repo, "rev-parse", "--verify", f"{pin}^{{commit}}").decode().strip()
    if resolved != commit:
        raise ValueError("Manifest object does not resolve to the retained import parent")
    return "object-verified"


def retained_import(source, revision, name, expected_tree):
    """Verify the subtree's recorded parent and tree using reachable import history."""
    path = f"upstream/{name}"
    commits = git(source, "log", "--first-parent", "--format=%H", revision, "--", path).decode().splitlines()
    for imported in commits:
        header = git(source, "show", "-s", "--format=%P%n%B", imported).decode().splitlines()
        if not header:
            continue
        parents = header[0].split()
        if f"git-subtree-dir: {path}" not in header or len(parents) != 2:
            continue
        commit = parents[1]
        if f"git-subtree-split: {commit}" not in header:
            raise ValueError(f"{name}: import's split trailer differs from its second parent")
        tree = git(source, "rev-parse", f"{commit}^{{tree}}").decode().strip()
        imported_tree = git(source, "rev-parse", f"{imported}:{path}").decode().strip()
        if tree != expected_tree or imported_tree != expected_tree:
            raise ValueError(f"{name}: retained import parent or original subtree differs from the selected tree")
        return imported, commit
    raise ValueError(f"{name}: no retained subtree import parent found")


def recorded_binding(source, revision, name, pin, commit):
    """Check retained audit text when present; it is not a recovered Git tag object."""
    path = f"{revision}:components/{name}.md"
    try:
        text = git(source, "show", path).decode()
    except ValueError:
        return "record-unavailable"
    match = re.search(r"annotated tag object `([0-9a-f]{40})`, which resolves to commit `([0-9a-f]{40})`", text)
    if not match or not match[1].startswith(pin) or match[2] != commit:
        raise ValueError(f"{name}: component audit pin differs from the manifest or retained parent")
    return "record-matches"


def compare(upstream, expected_tree, version, pin, commit):
    binding = manifest_binding(upstream, pin, commit)
    tree = git(upstream, "rev-parse", f"{commit}^{{tree}}").decode().strip()
    if tree != expected_tree:
        raise ValueError("Pinned commit tree differs from the imported subtree")
    candidates = []
    for tag in git(upstream, "tag", "--list").decode(errors="replace").splitlines():
        match = re.fullmatch(VERSION, tag)
        if match:
            number = tuple(map(int, match.groups()))
            if number > version:
                candidates.append((number, tag))
    if not candidates:
        return {"status": "no-newer-local-tag", "pinned_commit": commit, "local_manifest_binding": binding}
    _, tag = min(candidates)
    target = git(upstream, "rev-parse", "--verify", f"refs/tags/{tag}^{{commit}}")
    target = target.decode().strip()
    fields = git(upstream, "diff", "--name-status", "-z", "--no-renames",
                 "--no-ext-diff", "--no-textconv", commit, target, "--").split(b"\0")[:-1]
    return {
        "status": "compared",
        "pinned_commit": commit,
        "local_manifest_binding": binding,
        "candidate_tag": tag,
        "candidate_commit": target,
        "changes": [
            {"status": status.decode(), "path": os.fsdecode(path)}
            for status, path in zip(fields[::2], fields[1::2])
        ],
    }


def provenance(source, revision, entry):
    name, url, tag, _, pin = entry
    tree = git(source, "rev-parse", f"{revision}:upstream/{name}").decode().strip()
    imported, commit = retained_import(source, revision, name, tree)
    binding = manifest_binding(source, pin, commit)
    return {"tag": tag, "manifest_pin": pin, "commit": commit, "import_commit": imported,
            "subtree": tree, "manifest_binding": binding,
            "recorded_binding": recorded_binding(source, revision, name, pin, commit),
            "evidence_url": f"{url}/-/commit/{commit}"}

def read_pins(source, ref):
    revision = git(source, "rev-parse", "--verify", "--end-of-options",
                   f"{ref}^{{commit}}").decode().strip()
    entries = git(source, "show", f"{revision}:MANIFEST.md").decode()
    return revision, {entry[0]: entry for entry in pins(entries)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("upstreams", type=Path, help="directory of local KDE repositories named by component")
    parser.add_argument("--source", type=Path, default=Path(__file__).resolve().parents[1],
                        help="Mytop Plasma checkout (reads committed HEAD)")
    parser.add_argument("--component", help="report on a single manifest component")
    parser.add_argument("--previous", help="previous committed manifest revision in the source checkout")
    parser.add_argument("--current", default="HEAD", help="current committed manifest revision (default: HEAD)")
    args = parser.parse_args()

    try:
        revision, current = read_pins(args.source, args.current)
        previous_revision, previous = (None, {})
        if args.previous is not None:
            previous_revision, previous = read_pins(args.source, args.previous)
        selected = [name for name in sorted(current.keys() | previous.keys())
                    if args.component in (None, name)]
        if not selected:
            raise ValueError(f"Unknown manifest component: {args.component}")
    except ValueError as error:
        parser.error(str(error))

    reports = []
    for name in selected:
        entry = current.get(name)
        report = {"component": name, "current_pin": None, "previous_pin": None}
        try:
            if name in previous:
                report["previous_pin"] = provenance(args.source, previous_revision, previous[name])
            if entry is None:
                report["status"] = "removed"
                reports.append(report)
                continue
            _, url, tag, version, pin = entry
            report.update(pinned_tag=tag, manifest_pin=pin,
                          current_pin=provenance(args.source, revision, entry))
            upstream = args.upstreams / name
            if not ((upstream / ".git").exists() or (upstream / "HEAD").is_file()):
                raise ValueError("Local KDE repository missing")
            tree = git(args.source, "rev-parse", f"{revision}:upstream/{name}").decode().strip()
            report.update(compare(upstream, tree, version, pin, report["current_pin"]["commit"]))
            if "candidate_commit" in report:
                report["candidate_evidence_url"] = f"{url}/-/commit/{report['candidate_commit']}"
        except (OSError, ValueError) as error:
            report.update(status="unavailable", reason=str(error))
        reports.append(report)
    print(json.dumps({"source_revision": revision, "previous_source_revision": previous_revision,
                      "components": reports}, indent=2))
    return int(any(report["status"] == "unavailable" for report in reports))


if __name__ == "__main__":
    raise SystemExit(main())
