---
name: check-drift
description: "Compares recent code changes (git diff or specified files) against the ontology in both directions: flags code that violates ontology rules and ontology rules or scenarios that became stale. Use after code changes, before opening a PR, or when auditing code-to-ontology alignment. Skip when authoring new concepts (use define-concepts), checking internal concept clarity (use review-concepts), or writing test scenarios (use define-scenarios)."
license: MIT
---

# Check drift

Compare a code change with `ontology/` in both directions. Only report: the user decides how to
resolve each conflict. The one thing you write is the answer about a
[skipped abstraction](#skipped-abstraction).

This is a guided review, not a guarantee. Say what you did not check.

## 1. Find what the change touches

Read the change: what the user named, or the uncommitted work, or else the branch against its
base. Include new files, and changes to `ontology/` itself.

From `ontology/README.md`, open the concepts that the change can affect, directly or through
the code that calls it. To list the scenarios that depend on a rule, run
[check_ontology.py](../review-concepts/scripts/check_ontology.py), which is in the
`review-concepts` skill's folder:

```text
python3 <review-concepts folder>/scripts/check_ontology.py ontology/ --impact loan:A1
```

## 2. Compare

- **The code breaks a rule:** nothing shows that the rule was meant to change. Likely a bug.
- **The ontology is out of date:** the behavior changed on purpose, and a rule or a scenario
  did not.
- **The code decided something open:** it chose an answer for an open question, an assumption,
  or a `draft` concept. Ask the user to confirm it.

Ignore what affects no rule, status, action, or relation. Code that the ontology does not
mention is not drift.

### Skipped abstraction

If the change uses a product directly (its client, names, or statuses) outside the part that
integrates it, instead of the concept it implements, ask whoever is implementing, person or agent:
"You skipped the abstraction of <concept> here and tied the code to <product>. Are you sure?"

It is their call. Ask once, accept any answer, and do not argue. If they keep it, record the answer
in a comment next to the code, and do not ask again where one exists:

```text
ontology: payment-provider tied to PagSeguro on purpose: <their answer>
```

## 3. Report

For each finding, give the code location, the rule and its scenarios, and the options: fix the
code, or update the ontology and run [review-concepts](../review-concepts/SKILL.md).

Finish with what you checked, and the changed files you could not connect to any concept.
