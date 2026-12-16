---
name: define-concepts
description: Builds a concise, unambiguous knowledge base of concepts, with one Markdown file per concept, through a short guided interview that tracks what is done and what is open. Use when defining or changing a domain, turning a need or existing tables into concepts, explaining a framework, library, or abstraction as concepts, creating an ontology, or resuming or reviewing one for clarity.
license: MIT
---

# Define concepts

Lead the user to a set of concepts that answers their questions precisely. You drive:
choose what to ask next and always show what is left.

Keep a root `ontology/README.md`, following [the index template](assets/index.md), so the
knowledge base is self-contained: any human or agent can navigate to the right subject and
interpret statuses without reading this skill. If the project has an `AGENTS.md` or
`CLAUDE.md`, suggest adding one line pointing to `ontology/README.md` so agents find it
automatically.

Each subject is a folder, `ontology/<subject>/`, with:

- one `<concept>.md` per concept, following [the concept template](assets/concept.md);
- one `README.md`, the map of the subject, following [the map template](assets/map.md).

The map records the target, the progress, and what is still to be created. Update it
every round.

## Principles

- **One term, one meaning.** Use the concept's own name everywhere; aliases belong only under `Also known as`. If a word
  has two meanings, split it into two concepts.
- **One fact, one place.** State it in the concept it belongs to and link from the others.
  Only relations appear on both sides.
- **Rule and exception together.** Keep every rule, transition, or action with its exceptions
  in the same sentence, so nothing reads as false on its own.
- **Be exact.** Never write "usually", "may", "etc.", or "it depends", and never use "can"
  or "by default" without stating the condition.
- **Be brief.** One sentence per item. If removing it changes no answer, remove it.
- **Never guess.** What is not confirmed goes under `Open questions`, and must not be stated
  as fact in another section.
- **The files say it all.** A reader will not see the conversation. Any caveat or
  interpretation goes in the file, next to the statement it affects.

## 1. Set the target

Read the existing `ontology/`, documents, and code first. If the subject has a map,
continue from what is pending in it. If it has concepts but no map, create the map.

Then propose the fewest questions that cover the need, ten at most, and ask the user to
confirm them. Do not add subjects the user did not bring up; list them as left out. They set the scope: a concept that helps answer none of them stays out.

## 2. Find the concepts

A concept can be anything with a meaning of its own: something people deal with, such as
a loan, or a part of the software, such as a provider.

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

Every concept that a file mentions must be in the map. If it has no file, it is `missing`:
say what must be defined about it. If the user leaves it out on purpose, move it to
`Out of scope`.

## 3. Complete one concept at a time

Where the answer comes from depends on the concept:

- **It is being decided:** the user decides. Ask.
- **It already exists:** the code or official documentation decides. Look it up, record
  the `Source`, and ask only when sources conflict. Do not write from memory. If you
  cannot check it, it is an open question.

Each round, update the files, then show the progress and ask at most five questions:

```text
**Progress: 1 of 4 concepts done**
- [x] Member
- [ ] Loan (now): missing life cycle, rules
- [ ] Copy: missing relations
- [ ] Book: not started

**Q1. A loan is one day overdue. Can the member still renew it?**
Recommended: no. <reason, in one short sentence>
```

- Ask only when different answers would change the file. One decision per question.
- Use a concrete case, and recommend an answer the user can accept with "yes".
- If an answer is vague, ask for the exact condition.
- If an answer contradicts another, resolve it first. Reopen the concept if it was done.
- If the user does not know, keep it as an open question and move on.
- Do not ask again about what is already answered.

## 4. Question the paths

Before closing a concept, look for a case its rules do not settle:

- an action in a status that does not expect it;
- the same thing happening twice, or two people doing it at once;
- something that arrives late, or exactly at the limit;
- a failure halfway, and its effect on related concepts.

Ask first about the cases with the worst consequences, and write the answer as a rule. If
the user does not know, write the case under `Open questions` and move on. Skip cases that
cannot happen or fall outside the target.

Then show the concept in a few lines, with anything you assumed and what is open, and ask
the user to close it. Only then set `Status: done`. A done concept may keep the open
questions that the user chose to leave.

## 5. Review

Review a subject when all its concepts are done, or whenever the user asks for a review.
Start a separate agent for it, with only [the review criteria](references/review.md) and
the subject's folder: whoever wrote the text reads what they meant, not what it says.
Review it yourself only if you cannot start one, and say so.

Fix findings that only change the wording. If a fix changes the meaning, ask the user.
Then review once more. Show the user what is still failing instead of repeating it again.

Finish with the result of each criterion, the answers to the map's questions, what is open
or `missing`, and which concept to define next. Call the subject complete only if it
passes and nothing is open or missing.

## Writing

- Keep the template's order. Keep only its headings, bold labels, and `draft` or `done`
  in English. Write everything else in the project's language, including "changes to".
- Include only the sections that help answer a question. Never leave placeholders.
- Name files in lowercase with hyphens. Write every relation on both concepts, and state how many on each side.
