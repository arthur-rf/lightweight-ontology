#!/usr/bin/env python3
"""Deterministic validator and impact analyzer for lightweight-ontology Markdown folders."""

from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

MAX_CONCEPTS = 12
MAX_QUESTIONS = 10
MAX_CONCEPT_LINES = 50

VALID_FILE_STATUSES = {"active", "draft"}
VALID_MAP_STATUSES = {"active", "draft", "missing"}
SECTION_RE = re.compile(r"^##\s+(.+?)\s*$", re.M)
LINK_RE = re.compile(r"\]\(([^)]+)\)")
STATUS_RE = re.compile(r"^\*\*Status:\*\*\s+(\S+)\s*$", re.M)
ID_LINE_RE = re.compile(r"^-\s+\*\*\[([A-Z]\d+)\](?:\*\*|\s+[^\n]*?\*\*:?)")


@dataclass
class ConceptInfo:
    """Parsed metadata and rule/action IDs for one concept file."""

    subject: str
    slug: str
    path: Path
    status: str | None
    open_questions: int
    has_lifecycle: bool
    ids: dict[str, str] = field(default_factory=dict)
    relations: set[str] = field(default_factory=set)
    backlinks: set[str] = field(default_factory=set)


def extract_section(text: str, heading: str) -> str:
    """Return the markdown body under `## <heading>`, or empty string if absent."""
    matches = list(SECTION_RE.finditer(text))
    for idx, m in enumerate(matches):
        if m.group(1).strip().lower() == heading.lower():
            start = m.end()
            end = matches[idx + 1].start() if idx + 1 < len(matches) else len(text)
            return text[start:end]
    return ""


def parse_table_rows(section_text: str) -> list[list[str]]:
    """Parse markdown table data rows (skipping header and separator)."""
    lines = [ln.strip() for ln in section_text.splitlines() if ln.strip().startswith("|")]
    if len(lines) < 3:
        return []
    rows = []
    for ln in lines[2:]:
        cells = [c.strip() for c in ln.strip("|").split("|")]
        rows.append(cells)
    return rows


def discover_subjects(root: Path) -> list[Path]:
    """Return subject directories under `root`, or `[root]` if `root` is itself a subject."""
    readme = root / "README.md"
    if readme.is_file() and "## Concepts" in readme.read_text(encoding="utf-8"):
        return [root]
    subjects = []
    for sub in sorted(root.iterdir()):
        if not sub.is_dir() or sub.name.startswith("."):
            continue
        sub_readme = sub / "README.md"
        if sub_readme.is_file() and "## Concepts" in sub_readme.read_text(encoding="utf-8"):
            subjects.append(sub)
    return subjects


def check_links(root: Path, errors: list[str]) -> None:
    """Check all relative markdown links across `.md` files (excluding `assets/`)."""
    for md in sorted(root.rglob("*.md")):
        if "assets" in md.parts:
            continue
        text = md.read_text(encoding="utf-8")
        for raw_target in LINK_RE.findall(text):
            target = raw_target.strip()
            if not target or target.startswith("#") or "://" in target or target.startswith("mailto:"):
                continue
            rel_path = target.split("#", 1)[0]
            if not rel_path:
                continue
            if not (md.parent / rel_path).exists():
                errors.append(f"broken link in {md.relative_to(root)}: {raw_target}")


def check_local_sources(concept_file: Path, root: Path, errors: list[str]) -> None:
    """Verify any local relative links inside `**Source:**` exist."""
    for line in concept_file.read_text(encoding="utf-8").splitlines():
        if line.startswith("**Source:**"):
            for raw_target in LINK_RE.findall(line):
                target = raw_target.strip()
                if not target or "://" in target or target.startswith("mailto:"):
                    continue
                rel_path = target.split("#", 1)[0]
                if rel_path and not (concept_file.parent / rel_path).exists():
                    errors.append(f"missing local Source target in {concept_file.relative_to(root)}: {raw_target}")


def parse_concept(subject_name: str, concept_file: Path, root: Path, errors: list[str]) -> ConceptInfo:
    """Parse and validate a single concept `.md` file."""
    text = concept_file.read_text(encoding="utf-8")
    rel = concept_file.relative_to(root)
    st_match = STATUS_RE.search(text)
    status = st_match.group(1) if st_match else None
    if status not in VALID_FILE_STATUSES:
        errors.append(f"invalid status in {rel}: {status!r} (expected one of {sorted(VALID_FILE_STATUSES)})")

    oq_sec = extract_section(text, "Open questions")
    open_q = len(re.findall(r"^- ", oq_sec, re.M)) if oq_sec else 0
    has_lifecycle = bool(extract_section(text, "Life cycle").strip())

    ids: dict[str, str] = {}
    for heading in ("Rules", "Actions"):
        sec = extract_section(text, heading)
        for line in sec.splitlines():
            m = ID_LINE_RE.match(line.strip())
            if m:
                ident = m.group(1)
                if ident in ids:
                    errors.append(f"duplicate ID [{ident}] in {rel}")
                ids[ident] = line.strip()

    relations: set[str] = set()
    rel_sec = extract_section(text, "Relations")
    for raw_target in LINK_RE.findall(rel_sec):
        target = raw_target.strip().split("#", 1)[0]
        if "://" in target or not target:
            continue
        resolved = (concept_file.parent / target).resolve()
        if resolved.parent == concept_file.parent.resolve() and resolved.name != "README.md":
            relations.add(resolved.stem)

    check_local_sources(concept_file, root, errors)
    return ConceptInfo(
        subject=subject_name,
        slug=concept_file.stem,
        path=concept_file,
        status=status,
        open_questions=open_q,
        has_lifecycle=has_lifecycle,
        ids=ids,
        relations=relations,
    )


def validate_subject(
    subject_dir: Path, root: Path, errors: list[str], warnings: list[str]
) -> tuple[dict[str, ConceptInfo], list[tuple[Path, int, list[str]]]]:
    """Validate one subject directory and return parsed concepts and scenario rows."""
    subject_name = subject_dir.name
    map_file = subject_dir / "README.md"
    map_text = map_file.read_text(encoding="utf-8")
    concepts_sec = extract_section(map_text, "Concepts")
    map_rows = parse_table_rows(concepts_sec)

    map_entries: dict[str, tuple[str, str]] = {}
    for cells in map_rows:
        if len(cells) < 3:
            errors.append(f"malformed row in {map_file.relative_to(root)}: {cells}")
            continue
        concept_cell, status_cell, pending_cell = cells[0], cells[1], cells[2]
        if status_cell not in VALID_MAP_STATUSES:
            errors.append(f"invalid map status in {map_file.relative_to(root)}: {status_cell!r}")
        link_m = LINK_RE.search(concept_cell)
        if link_m:
            target = link_m.group(1).split("#", 1)[0]
            slug = Path(target).stem
            if slug in map_entries:
                errors.append(f"duplicate concept row for {slug} in {map_file.relative_to(root)}")
            map_entries[slug] = (status_cell, pending_cell)
        elif status_cell != "missing":
            errors.append(f"non-missing row without file link in {map_file.relative_to(root)}: {concept_cell}")

    concept_files = sorted(p for p in subject_dir.glob("*.md") if p.name != "README.md")
    if len(concept_files) > MAX_CONCEPTS:
        warnings.append(
            f"{subject_name} has {len(concept_files)} concepts (more than {MAX_CONCEPTS}): cut, merge, or split it"
        )
    questions = len(re.findall(r"^\d+\. ", extract_section(map_text, "Questions"), re.M))
    if questions > MAX_QUESTIONS:
        warnings.append(f"{subject_name} has {questions} questions (more than {MAX_QUESTIONS}): cut or split it")
    for cf in concept_files:
        size = sum(1 for ln in cf.read_text(encoding="utf-8").splitlines() if ln.strip())
        if size > MAX_CONCEPT_LINES:
            warnings.append(
                f"{cf.relative_to(root)} has {size} non-blank lines (more than {MAX_CONCEPT_LINES}): cut or split it"
            )

    concepts: dict[str, ConceptInfo] = {}
    for cf in concept_files:
        info = parse_concept(subject_name, cf, root, errors)
        concepts[info.slug] = info
        if info.slug not in map_entries:
            errors.append(f"concept missing from {map_file.relative_to(root)}: {cf.name}")
            continue
        m_status, m_pending = map_entries[info.slug]
        if info.status and m_status != info.status:
            errors.append(
                f"status mismatch for {cf.relative_to(root)}: file={info.status!r} vs map={m_status!r}"
            )
        if info.open_questions > 0:
            expected_phrase = f"{info.open_questions} open question"
            if expected_phrase not in m_pending:
                errors.append(
                    f"open questions mismatch for {cf.relative_to(root)}: "
                    f"file has {info.open_questions}, map pending={m_pending!r}"
                )
        elif "open question" in m_pending:
            errors.append(
                f"open questions mismatch for {cf.relative_to(root)}: file has 0, map pending={m_pending!r}"
            )

    # Check bidirectional relations within the subject
    for slug, info in concepts.items():
        for other in sorted(info.relations):
            if other not in concepts:
                errors.append(f"relation target missing in {info.path.relative_to(root)}: {other}.md")
                continue
            concepts[other].backlinks.add(slug)
            if slug not in concepts[other].relations:
                errors.append(
                    f"missing reciprocal relation: {info.path.relative_to(root)} links to "
                    f"{other}.md, but {other}.md does not link back under ## Relations"
                )

    # Validate scenarios/ if present
    scenario_rows_all: list[tuple[Path, int, list[str]]] = []
    sc_dir = subject_dir / "scenarios"
    if sc_dir.is_dir():
        sc_readme = sc_dir / "README.md"
        if not sc_readme.is_file():
            errors.append(f"missing scenarios index: {sc_readme.relative_to(root)}")
            sc_map_entries: dict[str, tuple[str, str, str]] = {}
        else:
            sc_rows = parse_table_rows(sc_readme.read_text(encoding="utf-8"))
            sc_map_entries = {}
            for cells in sc_rows:
                if len(cells) < 4:
                    errors.append(f"malformed row in {sc_readme.relative_to(root)}: {cells}")
                    continue
                lm = LINK_RE.search(cells[0])
                if lm:
                    slug = Path(lm.group(1).split("#", 1)[0]).stem
                    sc_map_entries[slug] = (cells[1], cells[2], cells[3])

        for sf in sorted(sc_dir.glob("*.md")):
            if sf.name == "README.md":
                continue
            s_rel = sf.relative_to(root)
            s_text = sf.read_text(encoding="utf-8")
            st_m = STATUS_RE.search(s_text)
            s_status = st_m.group(1) if st_m else None
            if s_status not in VALID_FILE_STATUSES:
                errors.append(f"invalid status in {s_rel}: {s_status!r}")

            table_lines = [ln.strip() for ln in s_text.splitlines() if ln.strip().startswith("|")]
            if len(table_lines) < 3:
                errors.append(f"missing scenario table in {s_rel}")
                continue
            headers = [c.strip().lower() for c in table_lines[0].strip("|").split("|")]
            if headers != ["ref", "given", "when", "then"]:
                errors.append(f"scenario table headers in {s_rel} must be Ref | Given | When | Then (got {headers})")
                continue

            data_rows = parse_table_rows(s_text)
            open_count = 0
            for r_idx, cells in enumerate(data_rows, 1):
                if len(cells) != 4:
                    errors.append(f"scenario row {r_idx} in {s_rel} does not have 4 columns: {cells}")
                    continue
                ref_cell, _, _, then_cell = cells
                if then_cell.strip().lower() == "open":
                    open_count += 1
                refs = [r.strip().strip("`") for r in ref_cell.split(",") if r.strip()]
                if not refs:
                    errors.append(f"empty Ref in {s_rel} row {r_idx}")
                for ref in refs:
                    if ref == "open":
                        continue
                    if ":" not in ref:
                        errors.append(f"invalid Ref {ref!r} in {s_rel} row {r_idx} (expected <concept>:<ID> or open)")
                        continue
                    c_slug, target_id = ref.split(":", 1)
                    if c_slug not in concepts:
                        errors.append(f"orphaned Ref {ref!r} in {s_rel} row {r_idx}: concept {c_slug}.md not found")
                        continue
                    c_info = concepts[c_slug]
                    if target_id == "lifecycle":
                        if not c_info.has_lifecycle:
                            errors.append(f"orphaned Ref {ref!r} in {s_rel} row {r_idx}: no ## Life cycle in {c_slug}.md")
                    elif target_id not in c_info.ids:
                        errors.append(
                            f"orphaned Ref {ref!r} in {s_rel} row {r_idx}: [{target_id}] not found in {c_slug}.md"
                        )
                scenario_rows_all.append((sf, r_idx, cells))

            if sc_readme.is_file():
                if sf.stem not in sc_map_entries:
                    errors.append(f"scenario file missing from {sc_readme.relative_to(root)}: {sf.name}")
                else:
                    m_st, m_tot, m_open = sc_map_entries[sf.stem]
                    if s_status and m_st != s_status:
                        errors.append(f"status mismatch in {sc_readme.relative_to(root)} for {sf.name}: {m_st} vs {s_status}")
                    if m_tot != str(len(data_rows)) or m_open != str(open_count):
                        errors.append(
                            f"count mismatch in {sc_readme.relative_to(root)} for {sf.name}: "
                            f"map=({m_tot}, {m_open}) vs actual=({len(data_rows)}, {open_count})"
                        )

    return concepts, scenario_rows_all


def run_impact(
    target: str,
    root: Path,
    all_concepts: dict[str, dict[str, ConceptInfo]],
    all_scenarios: list[tuple[Path, int, list[str]]],
    code_dir: Path | None,
) -> int:
    """Print impact report for a concept (`loan` / `loan.md`) or rule ID (`loan:A1`)."""
    norm = target.strip().strip("`")
    if ":" in norm:
        c_slug, rule_id = norm.split(":", 1)
        c_slug = c_slug.removesuffix(".md")
    else:
        c_slug, rule_id = norm.removesuffix(".md"), None

    print(f"Impact analysis for: {norm}")
    found_def = False
    for subj, c_map in sorted(all_concepts.items()):
        if c_slug in c_map:
            info = c_map[c_slug]
            found_def = True
            print(f"\nConcept: {info.path.relative_to(root)} (status: {info.status})")
            if rule_id:
                if rule_id == "lifecycle":
                    print(f"  Target: ## Life cycle (present={info.has_lifecycle})")
                elif rule_id in info.ids:
                    print(f"  Definition: {info.ids[rule_id]}")
                else:
                    print(f"  WARNING: ID [{rule_id}] not found in {info.path.relative_to(root)}")
            related = sorted(info.relations | info.backlinks)
            if related:
                print(f"  Related concepts in {subj}: {', '.join(f'{r}.md' for r in related)}")

    if not found_def:
        print(f"  WARNING: concept {c_slug!r} not found under {root}")

    print("\nImpacted scenario rows:")
    hits = 0
    for sf, r_idx, cells in all_scenarios:
        refs = [r.strip().strip("`") for r in cells[0].split(",") if r.strip()]
        match = any(
            (r == f"{c_slug}:{rule_id}" if rule_id else r.startswith(f"{c_slug}:"))
            for r in refs
        )
        if match:
            hits += 1
            print(f"  - {sf.relative_to(root)} row {r_idx} [{cells[0]}]: When {cells[2]} -> {cells[3]}")
    if hits == 0:
        print("  (none)")

    if code_dir is not None:
        print(f"\nCode references in {code_dir}:")
        needle = f"{c_slug}:{rule_id}" if rule_id else f"{c_slug}:"
        code_hits = 0
        skip_dirs = {".git", "node_modules", "target", ".venv", "__pycache__"}
        for p in sorted(code_dir.rglob("*")):
            if not p.is_file() or any(part in skip_dirs for part in p.parts):
                continue
            try:
                lines = p.read_text(encoding="utf-8").splitlines()
            except UnicodeDecodeError:
                continue
            for lno, line in enumerate(lines, 1):
                if "ontology:" in line and needle in line:
                    code_hits += 1
                    print(f"  - {p.relative_to(code_dir)}:{lno}: {line.strip()}")
        if code_hits == 0:
            print("  (none)")
    return 0


def main() -> int:
    """CLI entrypoint."""
    parser = argparse.ArgumentParser(description="Validate a lightweight-ontology folder.")
    parser.add_argument("path", type=Path, help="Path to ontology root or subject folder")
    parser.add_argument("--impact", help="Analyze impact for a concept (loan) or rule ID (loan:A1)")
    parser.add_argument("--code", type=Path, help="Optional code directory to scan for `ontology:` tags")
    args = parser.parse_args()

    root = args.path.resolve()
    if not root.exists():
        print(f"ERROR: path does not exist: {args.path}", file=sys.stderr)
        return 1

    errors: list[str] = []
    warnings: list[str] = []

    check_links(root, errors)
    subjects = discover_subjects(root)
    if not subjects:
        errors.append(f"no subject maps (README.md with '## Concepts') found under {args.path}")

    all_concepts: dict[str, dict[str, ConceptInfo]] = {}
    all_scenarios: list[tuple[Path, int, list[str]]] = []
    for subj in subjects:
        c_map, s_rows = validate_subject(subj, root, errors, warnings)
        all_concepts[subj.name] = c_map
        all_scenarios.extend(s_rows)

    if args.impact:
        run_impact(args.impact, root, all_concepts, all_scenarios, args.code.resolve() if args.code else None)
        return 1 if errors else 0

    for w in warnings:
        print(f"WARNING: {w}")
    for e in errors:
        print(f"ERROR: {e}", file=sys.stderr)

    if errors:
        print(f"FAILED: {len(errors)} error(s), {len(warnings)} warning(s)", file=sys.stderr)
        return 1

    total_concepts = sum(len(c) for c in all_concepts.values())
    print(
        f"OK: {len(subjects)} subject(s), {total_concepts} concept(s), "
        f"{len(all_scenarios)} scenario row(s), {len(warnings)} warning(s)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
