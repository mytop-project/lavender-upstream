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
        yield name, pin.split()[0], tuple(map(int, match.groups()[:3])), match[4]
    if not seen:
        raise ValueError("Manifest contains no component pins")


def compare(upstream, expected_tree, version, pin):
    commit = git(upstream, "rev-parse", "--verify", f"{pin}^{{commit}}").decode().strip()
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
        return {"status": "no-newer-local-tag", "pinned_commit": commit}
    _, tag = min(candidates)
    target = git(upstream, "rev-parse", "--verify", f"refs/tags/{tag}^{{commit}}")
    target = target.decode().strip()
    fields = git(upstream, "diff", "--name-status", "-z", "--no-renames",
                 "--no-ext-diff", "--no-textconv", commit, target, "--").split(b"\0")[:-1]
    return {
        "status": "compared",
        "pinned_commit": commit,
        "candidate_tag": tag,
        "candidate_commit": target,
        "changes": [
            {"status": status.decode(), "path": os.fsdecode(path)}
            for status, path in zip(fields[::2], fields[1::2])
        ],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("upstreams", type=Path, help="directory of local KDE repositories named by component")
    parser.add_argument("--source", type=Path, default=Path(__file__).resolve().parents[1],
                        help="Mytop Plasma checkout (reads committed HEAD)")
    parser.add_argument("--component", help="report on a single manifest component")
    args = parser.parse_args()

    try:
        revision = git(args.source, "rev-parse", "HEAD").decode().strip()
        manifest = git(args.source, "show", f"{revision}:MANIFEST.md").decode()
        selected = [entry for entry in pins(manifest) if args.component in (None, entry[0])]
        if not selected:
            raise ValueError(f"Unknown manifest component: {args.component}")
    except ValueError as error:
        parser.error(str(error))

    reports = []
    for name, tag, version, pin in selected:
        report = {"component": name, "pinned_tag": tag, "manifest_pin": pin}
        try:
            upstream = args.upstreams / name
            if not ((upstream / ".git").exists() or (upstream / "HEAD").is_file()):
                raise ValueError("Local KDE repository missing")
            tree = git(args.source, "rev-parse", f"{revision}:upstream/{name}").decode().strip()
            report.update(compare(upstream, tree, version, pin))
        except (OSError, ValueError) as error:
            report.update(status="unavailable", reason=str(error))
        reports.append(report)
    print(json.dumps({"source_revision": revision, "components": reports}, indent=2))
    return int(any(report["status"] == "unavailable" for report in reports))


if __name__ == "__main__":
    raise SystemExit(main())
