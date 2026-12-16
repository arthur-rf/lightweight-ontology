---
name: review-concepts
description: "Independently reviews a lightweight ontology subject folder against eight fixed clarity, thin-layer, and consistency criteria using another agent/model or a clean-context subagent. Use when checking an existing ontology for ambiguity, bloat, contradictions, or gaps, or as the review step after editing concepts. Skip when creating concepts from scratch (use define-concepts) or deriving test scenarios (use define-scenarios)."
license: MIT
---

# Review concepts

Check a subject's concept files (`ontology/<subject>/`) for clarity, consistency, and
completeness using an independent reader who has not seen the authoring conversation:
whoever wrote the text reads what they meant, not what it says.

## 1. Choose the reviewer

Unless the user already stated which reviewer to use, ask briefly before starting:

1. **Another agent or model (recommended if available):** run the review with a different
   LLM, model, or coding agent CLI the user has available—a second model catches blind
   spots the authoring model misses.
2. **Clean-context subagent (default):** start a separate agent in the current runtime with
   no conversation history.

Review it yourself only if you cannot start a separate agent, and state that explicitly.

## 2. Run the independent review

Give the reviewer **only**:

- [the review criteria](references/criteria.md);
- the subject's folder (`README.md` and concept `*.md` files directly inside it, excluding
  `scenarios/`).

Do not pass conversation history, explanations, or hints. The reviewer must not edit files.

## 3. Apply safe fixes and re-review once

- Fix findings that only change the wording.
- If a fix changes the meaning, **ask the user** before editing.
- After applying fixes, run one more independent review with the same clean-context rule.
  If anything still fails, show the user what is still failing instead of repeating again.

## 4. Report the result

Finish with:

1. `PASS` or `FAIL` for each of the eight criteria.
2. The answers to the map's questions, with their source files (or `"not in the files"`).
3. What remains under `Open questions` or `missing`, and which concept to define next.

Call the subject complete **only** if all eight criteria pass and nothing is open or
`missing`.
