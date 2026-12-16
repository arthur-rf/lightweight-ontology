# Lightweight Ontology

A **lightweight ontology in plain Markdown**, built for both humans and LLMs to read,
check, and keep aligned with code: **one short file per concept, stable rule IDs, and
deterministic validation.**

> **Status:** experimental toolkit under active iteration. There is no formal empirical
> benchmark against plain glossaries yet.

## The idea

A **lightweight ontology** states what exists in a subject, how those things relate, and
which rules apply to them—in plain Markdown rather than formal OWL/RDF. It covers business
domains and also the code concepts that support them, such as a framework or a solution
that plugs into several drivers.

Its heart is the **thin layer**: the least that answers the questions you chose. What
changes no decision stays out, and the reviewer fails a subject that is correct but heavier
than it needs to be.

```text
> A Copy has at most one active Loan at a time.
> [A1] borrow: refused if the member has an overdue loan or five or more active loans.
```

It separates **answering questions** from **authoring**:

- **Reading (selective):** start at `ontology/README.md` → open `<subject>/README.md` →
  read only the 1–2 concept files you need and follow links.
- **Authoring / reviewing:** read the entire `<subject>/` folder (a bounded context of
  ~12 concepts at most) to prevent contradictions.
- **Honest statuses:** `active` means reviewed and currently agreed (except items listed
  under `Open questions`), `draft` means unconfirmed, and `missing` means referenced with
  no file yet.

## Structure

```text
ontology/
├── README.md          # root index: navigation, bounded-context rules, status guide
└── library/           # one folder per subject (bounded context)
    ├── README.md      # subject map: questions, concept statuses, Out of scope
    ├── book.md        # one concept per file
    ├── copy.md
    ├── loan.md        # rules [R1..], actions [A1..]
    ├── member.md
    └── scenarios/     # optional test-ready scenarios referencing rule IDs
        ├── README.md
        ├── copy.md
        └── loan.md
```

Each concept uses only the sections it needs:

| Section | Answers |
| --- | --- |
| Description | What is it, and what sets it apart? |
| Also known as | What else is it called? |
| Source | Where is it defined in code or docs? |
| Properties | What describes it? |
| Variants | Which kinds are interchangeable, and how do they differ? |
| Relations | What does it connect to, and how many? |
| Life cycle | How does it start, change, and end? |
| How it works | What happens, step by step, and why? |
| Rules | What invariants (`[R1]`, `[R2]`) always hold? |
| Actions | What can be done (`[A1]`), by whom, and when is it refused? |
| When to use | When should it be used, and when not? |
| Example | Shortest 2–4 line case or code snippet |
| Open questions | What is undecided or unconfirmed? |

## Skills

Four small, composable skills work independently and compose cleanly:

| Skill | Purpose |
| --- | --- |
| [`define-concepts`](skills/define-concepts/SKILL.md) | Guided interview to define concepts, rule IDs, maps, and `ontology/README.md`; delegates review to `review-concepts`. |
| [`review-concepts`](skills/review-concepts/SKILL.md) | Independent review that holds complexity back: what to cut first, then ambiguity, contradictions, and claims without support. |
| [`define-scenarios`](skills/define-scenarios/SKILL.md) | Walks edge-case and failure paths over concepts to produce `Ref \| Given \| When \| Then` scenario tables linked to rule IDs. |
| [`check-drift`](skills/check-drift/SKILL.md) | Compares `git diff` or changed code against `ontology/` in both directions (`Code violates ontology` vs `Ontology is stale`). |

Install in Claude Code:

```text
/plugin marketplace add arthur-rf/lightweight-ontology
/plugin install ontology@lightweight-ontology
```

Usage:

```text
/ontology:define-concepts people should be able to borrow books
/ontology:define-concepts explain how our storage drivers work
/ontology:review-concepts ontology/library
/ontology:define-scenarios ontology/library
/ontology:check-drift
```

Templates for authoring by hand:
[index](skills/define-concepts/assets/index.md),
[subject map](skills/define-concepts/assets/map.md),
[concept](skills/define-concepts/assets/concept.md),
[scenarios index](skills/define-scenarios/assets/scenarios-index.md), and
[scenarios](skills/define-scenarios/assets/scenario.md).

## Deterministic checks & hooks

Prompts alone do not prevent drift.
[`check_ontology.py`](skills/review-concepts/scripts/check_ontology.py) (Python 3, no
dependencies) checks:

- broken relative Markdown links and local `Source:` paths;
- valid statuses (`active`, `draft`, `missing`);
- map consistency (statuses and `Open questions` counts);
- bidirectional `Relations` links within each subject;
- duplicate rule/action IDs and orphaned scenario `Ref`s;
- size: warns above 12 concepts or 10 questions per subject, or 50 lines per concept;
- impact analysis (`--impact <concept-or-id>`, optional `--code <dir>` for `ontology:` tags).

```bash
python3 skills/review-concepts/scripts/check_ontology.py <project>/ontology
python3 skills/review-concepts/scripts/check_ontology.py <project>/ontology --impact loan:A1
```

**Claude Code hook:** [`hooks/hooks.json`](hooks/hooks.json) acts only in projects with an
`ontology/` folder, and never blocks. It checks each ontology file that Claude edits, and on
the first code edit of a session it reminds Claude to run `check-drift`.

**Other agents and CI:** copy the script into the project and run it in CI or a pre-commit
hook.

## Examples

- [`library/`](examples/library/README.md): a business domain, with
  [scenarios](examples/library/scenarios/README.md).
- [`file-storage/`](examples/file-storage/README.md): a framework and infrastructure
  concept, with interchangeable drivers.

## Other agents

Every skill under `skills/` follows the open [Agent Skills](https://agentskills.io/specification)
format with no agent-specific tool calls or Claude lock-in. Only `.claude-plugin/` and
`hooks/` are specific to Claude Code. Supporting another agent (Cursor `.cursor-plugin/`,
Codex, OpenCode, or copying `skills/` into `.agents/skills/`) only requires a thin
harness adapter; automatic edit hooks are harness-specific per agent.

## Credits

The interview style is inspired by
[grill-me](https://github.com/mattpocock/skills) by Matt Pocock.

## License

[MIT](LICENSE)
