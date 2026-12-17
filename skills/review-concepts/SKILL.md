---
name: review-concepts
description: "Independently reviews a lightweight ontology subject folder: holds its complexity back (thin layer), then checks it for ambiguity, contradictions, and unsupported claims. Use when checking an existing ontology (and its scenarios) for bloat, ambiguity, contradictions, or gaps, or after editing concepts. Skip when creating concepts from scratch (use define-concepts), deriving test scenarios (use define-scenarios), or comparing against code diffs (use check-drift)."
license: MIT
---

# Review concepts

Check a subject (`ontology/<subject>/`) with a reader who has not seen the conversation:
whoever wrote the text reads what they meant, not what it says.

The reviewer holds the reins on complexity. A subject that is correct but heavier than its
questions and needs require does not pass.

## 1. Check the files

Run [`scripts/check_ontology.py`](scripts/check_ontology.py), from this skill's folder, and fix
its errors and missing links. What it says looks like code goes to the user with the failures of step
3: suggest removing it or saying it in business words. Without Python, say so and go on. `OK` means that the files fit together, not
that the rules are right.

```text
python3 <this skill's folder>/scripts/check_ontology.py ontology/
```

## 2. Review with a clean context

Use another agent or model if the user wants; otherwise, start a separate agent. Give it only
[the review criteria](references/criteria.md) and the subject's folder. Review it yourself only
if you cannot start one, and say so.

If a concept has a `Source`, also check its claims against that source.

## 3. Decide and fix, one round at a time

Stop after every review. Never fix or start another round without the user's answer.

1. Show the round number and the failures, cuts first. For each one, give the fix you suggest, and
   say whether it removes something or changes the meaning. A gap is a question, never text to add. It goes to
   `open-questions.md` only if it blocks a question or need of the map, as
   [define-concepts](../define-concepts/SKILL.md#what-becomes-an-open-question) says. List together
   the open questions you would drop, so that the user can rescue one by making it a question of the
   map.
2. Ask what to do: apply all the suggestions, choose one by one, or stop here.
3. Apply only what they chose. Then go back to step 1 with a new clean reviewer, and stop again.

So that the rounds come to an end:

- **What the user declined never comes back**, in this conversation or another. Before the next
  round, record it under `Settled in review` in the map, in one line with the reason if they gave
  one, so that every new reviewer reads it. If a reviewer raises it anyway, drop it without showing
  it. If something that was fixed comes back, the fix failed: say so.
- **Finish** when no failure is left besides those. "Optional" cuts do not call for another round.
- **Recommend stopping** when a fix causes a new failure, when reviewers contradict each other, or
  at the fifth round. Show what is left and let the user choose.

## 4. Report

When the rounds end, for whatever reason, give `PASS` or `FAIL` for each criterion, the answers to
the map's questions, what the user accepted as it is (it does not count as a failure), and the
result:

- **Complete:** everything passes, and nothing is open or `missing`.
- **Reviewed, with open questions:** everything passes, and what is open is listed. This is a
  valid place to stop.
- **Not passed:** what still fails stays in `draft`.
