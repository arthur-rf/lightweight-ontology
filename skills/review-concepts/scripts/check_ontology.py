#!/usr/bin/env python3
"""Check that the files of an ontology fit together, or list what depends on a concept or rule.

It checks form, not meaning. Needs Python 3.9 or later and no other package.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

MAX_CONCEPTS = 12
MAX_LINES = 50

CODE = re.compile(r"```.*?```|`[^`\n]*`", re.S)
LINK = re.compile(r"\]\(([^)\s#:]+\.md)(?:#[^)]*)?\)")
STATUS = re.compile(r"^\*\*Status:\*\* (draft|active)\s*$", re.M)
ITEM = re.compile(r"^\s*[-*] \*\*\[([A-Z]\d+)\]", re.M)
REF = re.compile(r"([\w-]+):([A-Z]\d+|lifecycle)")


def read(path: Path) -> str:
    """Return the text of a file, or nothing if it does not exist."""
    return path.read_text(encoding="utf-8") if path.is_file() else ""


def section(text: str, heading: str) -> str:
    """Return the body of a `## heading` section."""
    match = re.search(rf"^## {heading}\s*$(.*?)(?=^## |\Z)", text, re.M | re.S)
    return match.group(1) if match else ""


def links(text: str, folder: Path) -> list[Path]:
    """Return the Markdown files that the text links to."""
    return [(folder / target).resolve() for target in LINK.findall(CODE.sub("", text))]


def concepts_of(folder: Path) -> list[Path]:
    """Return the files of a folder, without its README.md."""
    return [path for path in sorted(folder.glob("*.md")) if path.name != "README.md"]


def rows(path: Path) -> list[str]:
    """Return the table lines of a file."""
    return [line for line in read(path).splitlines() if line.startswith("|")]


def subjects_of(root: Path) -> list[Path]:
    """Return the folder itself if it is a subject, or each folder in it that has Markdown."""
    if section(read(root / "README.md"), "Concepts"):
        return [root]
    return [path for path in sorted(root.iterdir()) if path.is_dir() and any(path.glob("*.md"))]


def check_subject(folder: Path) -> tuple[list[str], list[str]]:
    """Return the errors and warnings of one subject."""
    errors, warnings = [], []
    listed = section(read(folder / "README.md"), "Concepts").splitlines()
    files = concepts_of(folder)
    if not files:
        errors.append(f"{folder.name}: no concept")
    if len(files) > MAX_CONCEPTS:
        warnings.append(f"{folder.name}: more than {MAX_CONCEPTS} concepts: cut, merge, or split")

    known = set()
    for path in files:
        name, text = f"{folder.name}/{path.name}", read(path)
        status = STATUS.search(text)
        row = next((line for line in listed if f"({path.name})" in line), None)
        if not status:
            errors.append(f"{name}: needs a draft or active status")
        if row is None:
            errors.append(f"{name}: not in the map")
        elif status and f"| {status.group(1)} |" not in row:
            errors.append(f"{name}: the map shows another status")
        if sum(1 for line in text.splitlines() if line.strip()) > MAX_LINES:
            warnings.append(f"{name}: more than {MAX_LINES} lines: cut or split")

        ids = ITEM.findall(text)
        errors += [f"{name}: {item} is used twice" for item in sorted({i for i in ids if ids.count(i) > 1})]
        known |= {(path.stem, item) for item in ids}
        if section(text, "Life cycle"):
            known.add((path.stem, "lifecycle"))
        for other in links(section(text, "Relations"), folder):
            if other.is_file() and path.resolve() not in links(section(read(other), "Relations"), other.parent):
                errors.append(f"{name}: {other.name} does not list this relation back")

    for path in concepts_of(folder / "scenarios"):
        for row in rows(path):
            for ref in REF.findall(row.split("|")[1]):
                if ref not in known:
                    errors.append(f"{folder.name}/scenarios/{path.name}: {':'.join(ref)} does not exist")
    return errors, warnings


def impact(root: Path, target: str) -> None:
    """Print the concepts related to `concept[:ID]` and the scenarios that reference it."""
    slug, _, item = target.partition(":")
    for folder in subjects_of(root):
        if not (folder / f"{slug}.md").is_file():
            continue
        print(f"{folder.name}/{slug}.md")
        related = links(section(read(folder / f"{slug}.md"), "Relations"), folder)
        print("  related:", ", ".join(path.stem for path in related) or "none")
        for path in concepts_of(folder / "scenarios"):
            for row in rows(path):
                if any(ref[0] == slug and item in ("", ref[1]) for ref in REF.findall(row.split("|")[1])):
                    print(f"  scenario: {row}")


def main() -> int:
    """Run the command line."""
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("path", type=Path, help="the ontology folder, or one subject in it")
    parser.add_argument("--impact", metavar="CONCEPT[:ID]", help="list what depends on a concept or rule")
    args = parser.parse_args()
    root = args.path.resolve()
    if not root.is_dir():
        print(f"ERROR: not a folder: {args.path}")
        return 1

    errors, warnings = [], []
    for path in sorted(root.rglob("*.md")):
        missing = [link.name for link in links(read(path), path.parent) if not link.exists()]
        errors += [f"{path.relative_to(root)}: broken link to {name}" for name in missing]
    subjects = subjects_of(root)
    if not subjects:
        errors.append("no subject found")
    for folder in subjects:
        found = check_subject(folder)
        errors += found[0]
        warnings += found[1]
    for message in [f"WARNING: {w}" for w in warnings] + [f"ERROR: {e}" for e in errors]:
        print(message)
    if args.impact:
        impact(root, args.impact)
    elif not errors:
        print("OK")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
