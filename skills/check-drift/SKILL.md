---
name: check-drift
description: "Compares recent code changes (git diff or specified files) against the ontology in both directions: flags code that violates ontology rules and ontology rules or scenarios that became stale. Use after code changes, before opening a PR, or when auditing code-to-ontology alignment. Skip when authoring new concepts (use define-concepts), checking internal concept clarity (use review-concepts), or writing test scenarios (use define-scenarios)."
license: MIT
---

# Check drift

Compare code changes against `ontology/` in both directions so neither the code nor the
ontology drifts silently. Report findings first; do not edit code or ontology until the
user chooses how to resolve each conflict.

## 1. Run deterministic checks first

Run [check_ontology.py](../review-concepts/scripts/check_ontology.py), which is in the
`review-concepts` skill's folder, not in the project. If Python 3 is not available, say so
and go on:

```text
python3 <review-concepts folder>/scripts/check_ontology.py ontology/
```

Report any broken links, missing reciprocal relations, invalid statuses, or orphaned
scenario references immediately.

## 2. Identify scope and affected concepts

1. Read the change scope: what the user named, or the current `git diff` (staged and
   unstaged, or against the base branch).
2. Read `ontology/README.md`, then open only the subject map(s) and concept files whose
   domain, `Source:`, or rule IDs (`[R#]`, `[A#]`) overlap with the changed code.
3. For each touched concept or rule ID, run the same script with `ontology/ --impact <id>`
   (adding `--code .` if code/tests carry `ontology:` tags) to list affected scenarios and
   related concepts.

## 3. Check both directions

Classify every concrete mismatch into one of three buckets:

- **Code violates ontology (likely bug):** the code change breaks an `active` rule,
  action precondition, or life-cycle transition in `ontology/` with no sign that the
  business rule was meant to change.
- **Ontology is stale (likely intended change):** the code intentionally changed behavior,
  added a state or rule, or removed a constraint, leaving `ontology/` or `scenarios/`
  outdated.
- **Unsettled (`Open questions` / `missing`):** the code implemented a choice for a case
  currently listed under `Open questions`, `missing`, or an `open` scenario—ask the user
  to confirm whether to promote it into a rule.

Ignore formatting, refactors, or implementation details that do not affect any rule,
state, action, or relation. A code change that the ontology does not mention is not drift:
propose a new rule only if one of the map's questions needs it.

## 4. Report and wait for decision

For each finding, report:

1. **Direction:** `Code violates ontology` | `Ontology is stale` | `Resolves open question`.
2. **Code location:** file and symbol or diff hunk.
3. **Ontology reference:** concept file, rule ID (such as `loan:A1`), and impacted
   scenarios.
4. **Concrete options:** fix the code to match the rule, or update the concept (and
   impacted scenarios) and run [review-concepts](../review-concepts/SKILL.md).

If no mismatch is found, state which files and concepts were checked and confirm they are
aligned.
