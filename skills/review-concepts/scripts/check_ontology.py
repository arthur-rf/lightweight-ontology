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
MAX_OPEN = 2
OPEN = "open-questions.md"

CODE = re.compile(r"```.*?```|`[^`\n]*`", re.S)
LINK = re.compile(r"\]\(([^)\s#:]+\.md)(?:#[^)]*)?\)")
STATUS = re.compile(r"^\*\*Status:\*\* (draft|active)\s*$", re.M)
ITEM = re.compile(r"^\s*[-*] \*\*\[([A-Z]\d+)\]", re.M)
SPACES = r"\s+"
# snake_case anywhere. Capitals and camelCase only in backticks: without them, they may be acronyms or brands.
CODE_NAME = re.compile(r"(?<!\w)[A-Za-z0-9]+(?:_[A-Za-z0-9]+)+(?!\w)|`[A-Z]{2,}`|`[a-z]+(?:[A-Z][a-z0-9]*)+`")
DATE = re.compile(r"\b\d{4}-\d{2}-\d{2}\b|\b\d{1,2}/\d{1,2}/\d{4}\b")
SOURCE = re.compile(r"^\*\*Source:\*\*.*$", re.M)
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
    """Return the files of a folder, without its README.md and open questions."""
    return [path for path in sorted(folder.glob("*.md")) if path.name not in ("README.md", OPEN)]


def title_of(path: Path) -> str:
    """Return the name of a concept: its `# heading`."""
    match = re.search(r"^# (.+)$", read(path), re.M)
    return match.group(1).strip() if match else ""


def mention(title: str) -> re.Pattern:
    """Return a pattern for a concept's name, with the common English and Portuguese plurals."""
    plurals = {"y": "(?:y|ies)", "ão": "(?:ão|ões|ãos|ães)", "m": "(?:ms?|ns)", "l": "(?:ls?|is)"}
    words = []
    for word in title.split():
        ending = next((end for end in plurals if len(word) > 3 and word.lower().endswith(end)), "")
        stem = re.escape(word[: len(word) - len(ending)])
        words.append(stem + (plurals[ending] if ending else "(?:s|es)?"))
    return re.compile(rf"(?<![\w-]){SPACES.join(words)}(?![\w-])", re.I)


def unlinked(path: Path, files: list[Path]) -> list[str]:
    """Return the concepts that a section uses before linking to them. `files` can span subjects."""
    body = re.sub(r"^(?:# |\*\*(?:Status|Source|Also known as):).*$", "", read(path), flags=re.M)
    parts = re.split(r"^## (.+)$", CODE.sub("", body), flags=re.M)
    sections = [("the description", parts[0]), *zip(parts[1::2], parts[2::2])]
    # A name that this subject defines wins over the same name in another subject.
    own = {title_of(p).lower() for p in files if p.parent == path.parent}
    targets = [p for p in files if title_of(p) and (p.parent == path.parent or title_of(p).lower() not in own)]
    # Longer names first, so that "Order" is not found inside "Order line".
    targets.sort(key=lambda p: -len(title_of(p)))
    found: dict[str, list[str]] = {}
    for heading, text in sections:
        first_link = {}
        for link in LINK.finditer(text):
            first_link.setdefault((path.parent / link.group(1)).resolve(), link.start())
        # Blank what was already matched, keeping every position.
        text = re.sub(r"\[[^\]]*\]\([^)]*\)", lambda m: "." * len(m.group()), text)
        for target in targets:
            pattern = mention(title_of(target))
            match = pattern.search(text)
            text = pattern.sub(lambda m: "." * len(m.group()), text)
            if match and target != path and match.start() < first_link.get(target.resolve(), len(text)):
                name = target.name if target.parent == path.parent else f"{target.parent.name}/{target.name}"
                found.setdefault(name, []).append(heading)
    return [f"{name} is used without a link first in {', '.join(where)}" for name, where in found.items()]


def code_names(text: str) -> list[str]:
    """Return what looks like code. `Source` and `Implementations` may name it."""
    text = SOURCE.sub("", text)
    text = text.replace(section(text, "Implementations") or "\0", "")
    text = re.sub(r"\]\([^)]*\)", "]", text)
    return sorted({match.group().strip("`") for match in CODE_NAME.finditer(text)})


def rows(path: Path) -> list[str]:
    """Return the table lines of a file."""
    return [line for line in read(path).splitlines() if line.startswith("|")]


def subjects_of(root: Path) -> list[Path]:
    """Return the folder itself if it is a subject, or each folder in it that has Markdown."""
    if section(read(root / "README.md"), "Concepts"):
        return [root]
    return [path for path in sorted(root.iterdir()) if path.is_dir() and any(path.glob("*.md"))]


def items(text: str, start: str) -> list[str]:
    """Return the list items whose first line matches `start`, each with its continuation lines."""
    return re.findall(rf"^{start}.*(?:\n[ \t]+\S.*)*", text, re.M)


def check_questions(folder: Path, known: set) -> tuple[list[str], list[str]]:
    """Check that the map's questions point to rules, and that open questions block one of them."""
    errors, warnings = [], []
    opened = items(read(folder / OPEN), "- ")
    blocked = [number for line in opened for number in re.findall(r"^- \*\*Q(\d+)\*\*", line)]
    for number in sorted({n for n in blocked if blocked.count(n) > MAX_OPEN}):
        warnings.append(f"{folder.name}/{OPEN}: more than {MAX_OPEN} for question {number}: keep what decides the most")
    numbers = set()
    for question in items(section(read(folder / "README.md"), "Questions"), r"\d+\. "):
        number, (_, arrow, answer) = question.split(".")[0], question.partition("→")
        numbers.add(number)
        if not arrow:
            warnings.append(f"{folder.name}: question {number} points to no answer: add `→` and its rules, or `open`")
        for slug, ids in re.findall(r"\]\(([\w-]+)\.md\)((?:,?\s*[A-Z]\d+)+)", answer):
            missing = [item for item in re.findall(r"[A-Z]\d+", ids) if (slug, item) not in known]
            errors += [f"{folder.name}: question {number} points to {slug}:{item}, which does not exist" for item in missing]
        if arrow and bool(re.search(r"(?<!\w)open\b(?!-)", answer)) != (number in blocked):
            warnings.append(f"{folder.name}: question {number} and {OPEN} disagree on whether it is open")
    for line in opened:
        match = re.match(r"- \*\*(?:Q(\d+)|Need)\b", line)
        if not match or (match.group(1) and match.group(1) not in numbers):
            warnings.append(f"{folder.name}/{OPEN}: blocks no question or need of the map: {line.splitlines()[0]}")
    return errors, warnings


def check_subject(folder: Path, everything: list[Path]) -> tuple[list[str], list[str]]:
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

        warnings += [f"{name}: {message}" for message in unlinked(path, everything)]
        if code := code_names(text):
            warnings.append(f"{name}: looks like code, not a concept: {', '.join(code)}")
        if any(DATE.search(source) for source in SOURCE.findall(text)):
            warnings.append(f"{name}: the source has a date: name only the document and its section")

        for heading in ("Life cycle", "Actions"):
            if section(text, heading):
                warnings.append(f"{name}: say what is in {heading} as rules under What it does, and update what refers to them")
        if section(text, "Open questions"):
            warnings.append(f"{name}: move what is open to {OPEN}, if it blocks a question of the map")

        ids = ITEM.findall(text)
        errors += [f"{name}: {item} is used twice" for item in sorted({i for i in ids if ids.count(i) > 1})]
        known |= {(path.stem, item) for item in ids}
        if section(text, "Life cycle"):
            known.add((path.stem, "lifecycle"))
        for other in links(section(text, "Relations"), folder):
            if other.is_file() and path.resolve() not in links(section(read(other), "Relations"), other.parent):
                errors.append(f"{name}: {other.name} does not list this relation back")

    found = check_questions(folder, known)
    errors += found[0]
    warnings += found[1]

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
    everything = [path for folder in subjects for path in concepts_of(folder)]
    for folder in subjects:
        found = check_subject(folder, everything)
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
