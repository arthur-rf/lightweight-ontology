---
name: define-concepts
description: "Builds a concise, unambiguous lightweight ontology in Markdown (one file per concept) through a short guided interview that tracks progress. Use when defining or changing a domain, turning a need or existing tables into concepts, explaining a framework, infrastructure, or code abstraction (such as pluggable drivers) as concepts, or resuming concept work. Skip when only reviewing existing concepts (use review-concepts), generating test scenarios (use define-scenarios), or checking code drift (use check-drift)."
license: MIT
---

# Define concepts

Lead the user to a set of concepts that answers their questions precisely. You drive:
choose what to ask next and always show what is left.

Keep a root `ontology/README.md`, following [the index template](assets/index.md), so the
knowledge base is self-contained: any human or agent can navigate to the right subject and
interpret `active`/`draft`/`missing` statuses without reading this skill. If the project
has an `AGENTS.md` or `CLAUDE.md`, suggest adding one line pointing to `ontology/README.md`.

Each subject is a folder, `ontology/<subject>/`, with:

- one `<concept>.md` per concept, following [the concept template](assets/concept.md);
- one `README.md`, the map of the subject, following [the map template](assets/map.md).

The map records the target, the progress, and what is still to be created. Update it
every round.

## Principles

- **Thin layer.** This comes first. Write the least that answers the map's questions: the
  fewest concepts, sections, and sentences. A detail that changes no decision stays out,
  and so do tutorials and how the code works inside. When in doubt, leave it out.
- **One term, one meaning (per subject).** Each subject folder is a bounded context: use
  the concept's own name everywhere inside it, and put aliases only under `Also known as`.
  Cross-subject links qualify the subject (`../billing/customer.md`). If a word has two
  meanings inside one subject, split it into two concepts.
- **One fact, one place.** State each rule in the concept it belongs to and link from the
  others. Only reciprocal relation links appear on both sides.
- **Rule and exception together.** Keep every rule, transition, or action with its exceptions.
  When a rule has multiple exceptions, use readable sub-bullets instead of one nested sentence.
- **Be exact.** State every condition, overload, or configuration dependency explicitly
  instead of leaving `"usually"`, `"may"`, `"etc."`, `"can"`, or `"by default"` unqualified.
- **Be brief.** One sentence per item, and an example only when it clarifies a rule.
- **Never guess.** Unconfirmed items go under `Open questions` and must not be stated as
  fact elsewhere.
- **The files say it all.** A reader will not see the conversation. If the user tells you to
  assume something, write the rule and list it under `Open questions` as
  "Assumed: <rule ID>. Confirm?" until the user confirms it.

## 1. Set the target

When authoring or changing a subject, read the whole subject folder (`ontology/<subject>/`),
relevant documents, and code first to prevent contradictions (whereas answering questions
later uses selective navigation from `ontology/README.md`). If the subject already has a
map, continue from what is pending in it.

Propose the fewest questions that cover the need, ten at most, and ask the user to confirm
them. Do not add topics the user did not bring up; list them as `Out of scope`. If a
subject grows beyond ~12 concepts, suggest splitting it into smaller subjects.

## 2. Find the concepts

A concept can be anything with a meaning of its own: something people deal with, such as a
loan, or a part of the software, such as a driver. Many products need both. Keep them in
separate subjects, so that a business rule never depends on how the code supports it.

| What you find | Becomes |
| --- | --- |
| Has its own identity, life cycle, or rules | Concept |
| Only describes another thing | Property |
| Something done to it | Action |
| A stage it goes through | Life cycle status |
| A condition or guarantee | Rule |
| Interchangeable ways to fulfill one role | Variants of one concept |
| A feature, flow, or screen | Actions and rules of the concepts involved |

A table or class is evidence, not a concept: one may hold two concepts, and a join table
may hide one. Ask what unexplained codes mean.

Show each concept with one sentence, and what was left out. Once the user confirms,
create or update `ontology/README.md`, the map, and the files with `Status: draft`.

Every concept mentioned in a file must be in the map. If it has no file, mark it `missing`
with what must be defined. If left out on purpose, move it to `Out of scope`.

## 3. Complete one concept at a time

Where the answer comes from depends on the concept:

- **Being decided:** the user decides. Ask.
- **Already exists:** the code or official documentation decides. Look it up and record
  the `Source`. **Observed vs. intended:** do not canonize suspicious, accidental, or legacy
  code behavior as a domain rule—flag it as observed in code and ask whether it is
  intentional or a bug. If you cannot verify it, put it under `Open questions`.

Give every rule (`**[R1]**`, `**[R2]**`) and action (`**[A1]**`, `**[A2]**`) a stable ID
within its concept file so scenarios and code drift checks can reference it.

Each round, update the files, show progress, and ask at most five concrete questions:

```text
**Progress: 1 of 4 concepts active**
- [x] Member
- [ ] Loan (now): missing life cycle, rules
- [ ] Copy: missing relations
- [ ] Book: not started
```

- Ask only when different answers would change the file. One decision per question.
- For standard technical choices, propose a default the user can accept with `"yes"`. For
  business policies (incentives, permissions, refusal rules), offer two short options with
  tradeoffs instead of nudging `"yes"`.
- If an answer is vague, ask for the exact condition. If it contradicts another rule,
  resolve it first (reopening the concept to `draft` if it was `active`).
- If the user does not know, keep it under `Open questions` and move on.

## 4. Question the paths

Before closing a concept, check for unsettled cases: an action in an unexpected status,
duplicate or concurrent events (on both resources and per-user limits), late/boundary inputs,
and halfway failures. Write answers as rules or record unknowns under `Open questions`.

Show a brief summary (including assumptions and open items) and ask to close one concept—or
a batch of ready concepts—before setting `Status: active`. An `active` concept may keep
`Open questions` that the user explicitly chose to leave open.

## 5. Review

Run [review-concepts](../review-concepts/SKILL.md) on the subject's folder. It checks the
files, cuts what is not needed, and looks for ambiguity.

## Writing

- Keep the template's order. Keep only its headings, bold labels, IDs (`[R1]`, `[A1]`), and
  `draft` or `active` in English. Write everything else in the project's language.
- Only the title, the status, and the description are required. Include another section only
  if it helps answer a map question. Never leave placeholders.
- Name files in lowercase with hyphens. Write reciprocal relation links on both concepts,
  stating how many on each side.
