---
name: review-concepts
description: "Independently reviews a lightweight ontology subject folder: holds its complexity back (thin layer), then checks it for ambiguity, contradictions, and unsupported claims. Use when checking an existing ontology (and its scenarios) for bloat, ambiguity, contradictions, or gaps, or after editing concepts. Skip when creating concepts from scratch (use define-concepts), deriving test scenarios (use define-scenarios), or comparing against code diffs (use check-drift)."
license: MIT
---

# Review concepts

Check a subject (`ontology/<subject>/`) using an independent reader who has not seen the
authoring conversation: whoever wrote the text reads what they meant, not what it says.

The reviewer holds the reins on complexity. An ontology is a **thin layer**: a subject that
is correct but heavier than its questions need does not pass.

## 1. Run deterministic checks first

Run [`scripts/check_ontology.py`](scripts/check_ontology.py) from this skill's folder, not
from the project. If Python 3 is not available, say so and go on:

```text
python3 <this skill's folder>/scripts/check_ontology.py ontology/<subject>/
```

Fix or report any broken links, invalid statuses, missing reciprocal relations, duplicate
IDs, map count mismatches, or orphaned scenario `Ref`s before the independent review. Size
warnings mean cut or split: pass them on to the reviewer.

## 2. Choose the reviewer

Unless the user already chose one, ask briefly before starting:

1. **Another agent or model (recommended if available):** run the review with a different
   LLM, model, or coding agent CLI the user has available—a second model catches blind
   spots the authoring model misses.
2. **Clean-context subagent (default):** start a separate agent in the current runtime with
   no conversation history.

Review it yourself only if you cannot start a separate agent, and state that explicitly.

## 3. Pass A — Internal coherence (clean context)

Give the reviewer **only**:

- [the review criteria](references/criteria.md);
- the subject's folder (`README.md`, concept files, and `scenarios/` if present).

Do not pass conversation history, explanations, or hints. The reviewer must not edit files.

## 4. Pass B — Factual check against sources (when `Source:` exists)

Internal coherence does not prove a cited source actually supports the text. For every
concept with a `Source:`, verify the claims against the cited local code or official
documentation (including stated versions/overloads), and mark each concept explicitly as
**Verified against source** or **Not verified** (with reason). Concepts the user decided have
no source to check.

## 5. Fix and report

- Start with the cut list: what is removed needs no other fix. Show the cuts and **ask the
  user** before removing a rule, an action, or a concept.
- Apply findings that only change the wording. If a fix changes the meaning, **ask the user**.
- Never grow the subject to satisfy the reviewer. A gap goes to the user as a question.
- After fixes, run the checks and one more Pass A review. If anything still fails,
  show the user what failed instead of looping again.
- Finish with: (a) deterministic check result, (b) `PASS`/`FAIL` per criterion, (c) Pass B
  source verification status, (d) answers to the map's questions, and (e) remaining
  `Open questions`, `missing` concepts, or `open` scenarios.

Call the subject complete **only** if all eight criteria pass, any `Source:` claims are
verified, and nothing is open or `missing`.
