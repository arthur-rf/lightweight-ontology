---
name: review-concepts
description: "Independently reviews a lightweight ontology subject folder: holds its complexity back (thin layer), then checks it for ambiguity, contradictions, and unsupported claims. Use when checking an existing ontology (and its scenarios) for bloat, ambiguity, contradictions, or gaps, or after editing concepts. Skip when creating concepts from scratch (use define-concepts), deriving test scenarios (use define-scenarios), or comparing against code diffs (use check-drift)."
license: MIT
---

# Review concepts

Check a subject (`ontology/<subject>/`) with a reader who has not seen the conversation:
whoever wrote the text reads what they meant, not what it says.

The reviewer holds the reins on complexity. A subject that is correct but heavier than its
questions need does not pass.

## 1. Check the files

Run [`scripts/check_ontology.py`](scripts/check_ontology.py), from this skill's folder, and fix
what it reports. Without Python, say so and go on. `OK` means that the files fit together, not
that the rules are right.

```text
python3 <this skill's folder>/scripts/check_ontology.py ontology/
```

## 2. Review with a clean context

Use another agent or model if the user wants; otherwise, start a separate agent. Give it only
[the review criteria](references/criteria.md) and the subject's folder. Review it yourself only
if you cannot start one, and say so.

If a concept has a `Source`, also check its claims against that source.

## 3. Fix

- Start with the cuts. Ask the user before removing a rule, an action, or a concept, and before
  any fix that changes the meaning.
- Never grow the subject to satisfy the reviewer. A gap goes to the user as a question.
- Review once more after the fixes, and then show what still fails. Do not repeat again.

## 4. Report

Give `PASS` or `FAIL` for each criterion, the answers to the map's questions, and the result:

- **Complete:** everything passes, and nothing is open or `missing`.
- **Reviewed, with open questions:** everything passes, and what is open is listed. This is a
  valid place to stop.
- **Not passed:** what still fails stays in `draft`.
