#!/usr/bin/env python3
"""Validate component inventory coverage and references against a Git revision."""

import argparse
import re
import subprocess
from functools import lru_cache
from pathlib import Path

BASE = "7cbd72b74b9add7adf94ba0f5437f3807ee62dd2"
RECORDS = Path(__file__).resolve().parent
REPO = RECORDS.parent
FIELDS = (
    "SPDX evidence",
    "User-facing marks",
    "Build dependencies",
    "KWin dependency",
    "Wayland interfaces",
    "D-Bus interfaces",
    "Disposition",
)
DISPOSITIONS = {"consume-stock", "fork-later", "fork-now", "drop"}
REFERENCE = re.compile(r"([^`\n]+):([0-9]+)")


def git(*args):
    return subprocess.run(
        ["git", "-C", str(REPO), *args], check=True, capture_output=True
    ).stdout


@lru_cache(maxsize=1024)
def source_line_count(revision, path):
    try:
        contents = git("cat-file", "blob", f"{revision}:{path}")
    except subprocess.CalledProcessError:
        return None
    return contents.count(b"\n") + bool(contents and not contents.endswith(b"\n"))


def record_errors(record, revision):
    sections = re.split(r"^##[ \t]+(.+?)[ \t]*$", record.read_text(encoding="utf-8"), flags=re.M)
    names = sections[1::2]
    if len(names) != len(FIELDS) or set(names) != set(FIELDS):
        yield "expected exactly one section for each of " + ", ".join(FIELDS)

    for name, body in zip(names, sections[2::2]):
        tokens = re.findall(r"`([^`\n]+)`", body)
        if name == "Disposition" and (not tokens or tokens[0] not in DISPOSITIONS):
            yield f"{name}: first code span must be one of {', '.join(sorted(DISPOSITIONS))}"

        citations = [REFERENCE.fullmatch(token) for token in tokens]
        citations = [citation for citation in citations if citation]
        if not citations:
            yield f"{name}: expected a backticked source citation (path:line)"
        for citation in citations:
            path, line = citation.groups()
            if path.startswith("/") or any(part in {"", ".", ".."} for part in path.split("/")):
                yield f"{name}: invalid repository-relative path {path!r}"
                continue
            limit = source_line_count(revision, path)
            if limit is None or not 1 <= int(line) <= limit:
                yield f"{name}: source line does not exist at {path}:{line}"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", default=BASE, help="Git revision for source evidence")
    args = parser.parse_args()
    try:
        revision = git("rev-parse", "--verify", "--end-of-options", args.source + "^{commit}").decode().strip()
        upstream = git("ls-tree", "-d", "--name-only", "-z", f"{revision}:upstream")
    except subprocess.CalledProcessError as error:
        parser.exit(1, error.stderr.decode(errors="replace"))

    expected = {name for name in upstream.decode().split("\0") if name}
    records = {path.stem: path for path in RECORDS.glob("*.md")}
    errors = [f"missing record: {name}.md" for name in sorted(expected - records.keys())]
    errors.extend(f"unexpected record: {name}.md" for name in sorted(records.keys() - expected))
    for record in sorted(records.values()):
        try:
            errors.extend(f"{record.name}: {error}" for error in record_errors(record, revision))
        except (OSError, UnicodeError) as error:
            errors.append(f"{record.name}: {error}")

    if errors:
        parser.exit(1, "\n".join(errors) + "\n")
    print(f"Validated {len(records)} component records against {revision}.")


if __name__ == "__main__":
    main()
