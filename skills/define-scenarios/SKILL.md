---
name: define-scenarios
description: "Walks edge-case and validation paths over defined ontology concepts to generate concrete Given/When/Then scenarios linked to rule IDs. Use after concepts are active when exploring edge cases, failure paths, or preparing test inputs. Skip when concepts are not defined yet (use define-concepts), when reviewing clarity (use review-concepts), or when auditing code diffs (use check-drift)."
license: MIT
---

# Define scenarios

Turn the rules of a subject into concrete cases that a test can check, and expose the ones
that no rule settles. A case without an answer is still a result.

Write one `ontology/<subject>/scenarios/<concept>.md` per concept that has rules, actions, or a
life cycle, from [the scenario template](assets/scenario.md). Link the folder from the
subject's map.

## 1. Start from what is written

Read the subject's map, its concepts, and its existing scenarios. Work only on `active`
concepts; for the others, suggest [define-concepts](../define-concepts/SKILL.md) first.

Write the cases that the rules already settle without asking again.

## 2. Walk the paths

For each concept, look at the normal path, each reason for refusal, and what happens twice, at
the same time, late, at the limit, or halfway.

Each round, update the files, show the progress, and ask at most five questions, worst
consequences first. If the user does not know, write `open` under `Then` and move on.

If an answer reveals or changes a rule, propose updating the concept first. A scenario never
decides what its concept does not say.

## 3. Review

Show how many cases are settled and how many are `open`, and ask the user to close them. Then
run [review-concepts](../review-concepts/SKILL.md) on the subject. The scenarios become
`active` when the review passes.

## Writing

- **Thin:** the fewest rows that cover each rule, limit, and reason for refusal.
- **Concrete:** specific states, amounts, and dates. `Given` has everything that `Then` depends
  on.
- **One event per row**, with a result that can be observed.
- `Ref` names what decides the case: `loan:A1`, `loan:lifecycle`, or `open`.
- Keep headings and statuses in English. Write the rest in the project's language.
