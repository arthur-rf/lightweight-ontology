---
name: define-scenarios
description: "Walks edge-case and validation paths over defined ontology concepts to generate concrete 4-column (Ref | Given | When | Then) scenario tables linked to rule IDs. Use after concepts are active when exploring edge cases, failure paths, or preparing test inputs. Skip when concepts are not defined yet (use define-concepts), when reviewing clarity (use review-concepts), or when auditing code diffs (use check-drift)."
license: MIT
---

# Define scenarios

Turn a subject's concepts (`ontology/<subject>/`) into concrete, test-ready
`Ref | Given | When | Then` scenarios linked to stable rule IDs (`[R#]`, `[A#]`, or
`lifecycle`). A path without an answer is still a result: it is recorded as `open` so
tests and decisions do not miss it.

Write scenarios under `ontology/<subject>/scenarios/`:

- one `README.md`, following [the scenarios index template](assets/scenarios-index.md);
- one `<concept>.md` per concept that has **rules, actions, or a life cycle**, following
  [the scenario template](assets/scenario.md).

Link `scenarios/README.md` from the subject's map, so that readers find it.

## 1. Read the concepts first

Read `ontology/<subject>/README.md`, every concept file in that subject, and any existing
`scenarios/` files to resume from what is pending.

- Cover every concept that has **rules** (including static rules like uniqueness),
  **actions**, or a **life cycle**. List only truly passive concepts under
  `Skipped concepts` in `scenarios/README.md`.
- If a concept is still `draft` or `missing`, warn the user and suggest finishing it with
  [define-concepts](../define-concepts/SKILL.md) first, or proceed only on `active` concepts.
- Derive scenarios already settled by existing rules and actions without re-asking what is
  already written.

## 2. Walk the paths, one concept at a time

Probe the cases that expose ambiguity or become critical test cases:

- **Expected:** normal path from start to end, plus static rule enforcement.
- **Refused:** each action attempted when a precondition or invariant forbids it.
- **Incomplete or invalid state:** missing required relations or half-created records.
- **Repeated or simultaneous:** the same event twice, or concurrent requests hitting both
  resource locks and per-user limits.
- **Late or out of order:** an event arriving after expiration, deadline, or status change.
- **At the limit:** zero, one, the maximum, or the exact boundary date or time.
- **Halfway failure:** a failure mid-operation and its effect on related concepts.

Each round, update the scenario files and `scenarios/README.md`, show progress, and ask at
most five concrete questions about unsettled paths—worst consequences first (money, data
loss, perverse incentives, or inconsistent state).

- Present two short options with tradeoffs for business policies; if the user does not
  know, write `open` in both `Ref` (or the tested rule ID if known) and `Then`, and move on.
- Skip paths that fall under `Out of scope` or duplicate an existing row testing the exact
  same rule and outcome.
- For an existing system, look up behavior in code or official docs instead of guessing.

## 3. Keep concepts and scenarios aligned

- Every `Ref` must be `<concept>:<ID>`, `<concept>:lifecycle`, or `open`.
- If an answer reveals a new rule or contradicts a concept, propose updating the concept. If
  the user **declines** updating the concept, keep the scenario `open` with a note—never
  leave a scenario contradicting an `active` concept.
- Whenever a concept rule changes or reverts to `draft`, run
  [check_ontology.py](../review-concepts/scripts/check_ontology.py) with
  `ontology/<subject>/ --impact <id>` to list affected scenarios, and run [review-concepts](../review-concepts/SKILL.md) after edits.

## 4. Close and summarize

Show a brief summary (ready vs `open` rows) and ask to close one concept—or a batch—before
setting `Status: active`. Run
[check_ontology.py](../review-concepts/scripts/check_ontology.py) on the subject to confirm
that all `Ref`s and counts match.

## Writing

- **Thin:** the fewest rows that cover each rule, limit, and refusal. A row that repeats the
  rule and the outcome of another stays out.
- Keep headings and statuses (`Ref`, `Given`, `When`, `Then`, `Status`, `draft`, `active`,
  `open`) in English; write scenario text in the project's language.
- **Complete preconditions:** every state or eligibility condition that `Then` depends on
  must appear explicitly in `Given`.
- **One event per row:** each `When` is a single action or explicit concurrent pair of
  requests (naming the order or simultaneous trigger).
- **Observable:** `Then` states what a test can assert, including unchanged state and
  effects on related concepts.
