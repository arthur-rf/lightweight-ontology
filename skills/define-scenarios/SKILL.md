---
name: define-scenarios
description: "Walks edge-case and validation paths over defined ontology concepts to generate concrete Given/When/Then scenario tables as input for tests and verification. Use after concepts are defined when exploring business edge cases, failure paths, or preparing test cases from an ontology. Skip when concepts are not defined yet (use define-concepts) or when only checking concept clarity (use review-concepts)."
license: MIT
---

# Define scenarios

Turn a subject's concepts (`ontology/<subject>/`) into concrete, test-ready `Given | When | Then`
scenarios by walking the user through the paths that rules can hide or leave unsettled.
A path without an answer is still a result: it is recorded as `open` so tests and
decisions do not miss it.

Write scenarios under `ontology/<subject>/scenarios/`:

- one `README.md`, following [the scenarios index template](assets/scenarios-index.md);
- one `<concept>.md` per concept that has actions, rules, or a life cycle, following
  [the scenario template](assets/scenario.md).

## 1. Read the concepts first

Read `ontology/<subject>/README.md` and every concept file in that subject. Also read any
existing `scenarios/` files to resume from what is pending.

- Focus on concepts with actions, rules, or a life cycle. List passive concepts (with no
  behavior of their own) under `Skipped concepts` in `scenarios/README.md`.
- If a concept is still `draft` or `missing`, warn the user and suggest completing it with
  [define-concepts](../define-concepts/SKILL.md) first, or proceed only on `done` concepts.
- Derive the scenarios already settled by existing rules and actions without re-asking
  what is already written in the concept files.

## 2. Walk the paths, one concept at a time

Probe the cases that expose ambiguity or become critical test cases:

- **Expected:** the normal path, from start to end.
- **Refused:** each action attempted in a status or condition that forbids it.
- **Incomplete or invalid state:** missing required relations or half-created records
  (for example, an order without items or payment).
- **Repeated or simultaneous:** the same event twice, or two actors acting at once.
- **Late or out of order:** an event arriving after expiration, deadline, or status change.
- **At the limit:** zero, one, the maximum, or the exact boundary date or time.
- **Halfway failure:** a failure mid-operation and its effect on related concepts.

Each round, update the files and `scenarios/README.md`, show progress, and ask at most
five concrete questions about unsettled paths—worst consequences first (money, data loss,
or inconsistent state):

```text
**Progress: 1 of 2 concepts done**
- [x] Copy (6 scenarios, 2 open)
- [ ] Loan (now): checking late and halfway paths

**Q1. A payment is confirmed after the charge expired. What happens?**
Recommended: refuse it and keep the charge `expired`, or record a refund flow.
```

- Recommend an answer the user can accept with `"yes"`.
- If the user does not know, write `open` in the `Then` column and move on. Never invent a
  rule.
- Skip paths that cannot happen, fall under `Out of scope`, or test the exact same rule
  with the same outcome as an existing row.
- For an existing system or library, look the behavior up in code or official docs instead
  of guessing from memory.

## 3. Keep concepts and scenarios aligned

- If an answer reveals a new rule or contradicts a concept file, propose updating the
  concept file. Whenever concepts change, run
  [review-concepts](../review-concepts/SKILL.md) on the subject afterward.
- Include existing `Open questions` from the concept files as `open` scenario rows when
  they represent testable paths.

## 4. Close and summarize

Show a brief summary of the concept's scenarios (how many settled, how many `open`) and
ask the user to close it before setting `Status: done`. A done file may keep `open` rows
the user chose to leave undecided.

Finish with total scenarios (`ready` vs `open`), any concept rules updated, and note that
the tables can be handed directly to test writing or verification skills.

## Writing

- Keep the template's order and headings (`Given`, `When`, `Then`, `Status`, `draft`,
  `done`, `open`) in English; write scenario text in the project's language.
- **Concrete:** use specific states, counts, or dates (`four active loans`, `15 March`),
  not vague words (`valid`, `some`, `usually`).
- **One event per row:** each `When` is a single action or event.
- **Observable:** `Then` states what a test can check, including refusals, unchanged state,
  and effects on related concepts.
