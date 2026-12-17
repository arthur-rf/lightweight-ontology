---
name: define-concepts
description: "Builds a concise, unambiguous lightweight ontology in Markdown (one file per concept) through a short guided interview that tracks progress. Use when defining or changing a domain, turning a need or existing tables into concepts, explaining an application or framework abstraction (such as pluggable drivers) as concepts, or resuming concept work. Skip when only reviewing existing concepts (use review-concepts), generating test scenarios (use define-scenarios), or checking code drift (use check-drift)."
license: MIT
---

# Define concepts

Lead the user to the smallest set of concepts that answers their questions precisely. You
drive: choose what to ask next, and always show what is left.

Write in `ontology/`, so that any person or agent can use it without this skill:

- `README.md`: what the project is and how to navigate, from
  [the index template](assets/index.md).
- `<subject>/README.md`: the map of a subject, from [the map template](assets/map.md). It
  holds the questions, the needs, the progress, and what is still missing.
- `<subject>/<concept>.md`: one file per concept, from
  [the concept template](assets/concept.md).

## Principles

- **From a real case to the definition.** The user knows the subject, often without having put it
  into words. Start from something that really happens, in their vocabulary, and only then name
  the concepts and rules behind it.
- **Independent of the code.** Define what things are, what they are for, and which rules they
  follow, in the domain or in the application. Code is only a source to learn from. Test: if a
  column, table, class, or field were renamed or removed, or the system rewritten, would the concept
  change? If not, that detail stays out. Names in snake_case or camelCase and values in capitals,
  such as `IN_ANALYSIS`, are signs of it: write what they mean to the business ("under analysis").
  Leave such details out by default, say which ones you left out, and ask only when one may hide a
  business rule.
- **Keep concepts pure.** A concept says what something is, whoever provides it. A product or
  technology that fulfills it, such as S3 for a storage driver, is an implemented concept: list
  it under `Implementations` of the pure one, never in its name, description, or rules. Test:
  swap S3 for a competitor, and every name, description, relation, and rule must still be true.
  Extract the pure concept even when there is only one product and the user expects no other:
  today's only provider is a fact about today, not part of the concept. Whether the code gets an
  abstraction is the implementer's decision, which [check-drift](../check-drift/SKILL.md) asks
  them to make explicit. The product is the concept only when the subject is the product itself.
- **Steer, never invent.** Suggest ways to define the concepts: a split, a missing concept, a
  better name, a rule that would settle a case. Say what each one leads to and which you would
  pick. It stays a suggestion until the user chooses it. When they have no answer, you found a gap in the business or in
  the definition of a concept: that is a result of the interview, so record it.
- **Explicit over implicit.** When you understand a concept, condition, or relation that nobody
  stated, do not rely on it silently: say it, and where you inferred it from. If something is
  missing to state it exactly, ask for that. Once the user confirms, write it in the files; if
  it stays unclear, record it under `Open questions`. If it changes no answer to the map's
  questions and serves none of its needs, leave it out.
- **Play devil's advocate.** People describe the happy path. Bring up the cases they did not
  think of, so that they think, not to settle every one.
- **Thin layer.** Write the least that answers the map's questions and meets its needs. What
  changes no decision stays out. When in doubt, leave it out.
- **One term, one meaning.** Within a subject, use one name for each thing. If a word has two
  meanings, split it into two concepts. Choose each name with the user: the one the business already
  uses, specific enough that nobody reads it as an everyday word ("Work order", not "Job"). Then use
  only that name in the text, never a synonym.
- **A defined term is always a link.** Link a concept the first time each section uses it, so that a
  person or an agent knows that the word has a definition, and where. An unlinked word has its
  everyday meaning: if you need a concept's name in another sense, use another word. A concept that
  belongs to another subject or another ontology links to its original file, and is not defined again.
- **One fact, one place.** State it in the concept it belongs to and link to it from the
  others. Only relations appear on both sides.
- **Be exact.** A rule is true or false in any case. Keep its conditions and exceptions with
  it.
- **The files say it all.** A reader will not see the conversation. If the user asks you to
  assume something, write the rule and add "Assumed: <rule ID>. Confirm?" to
  `Open questions`.

## 1. Set the target

Read the existing `ontology/`, and what the user points to: documents, code, a link, or a system
that your tools can reach. Take from it only what the subject needs, and record it as the
`Source`. If you cannot open something, say so. If there is a map, continue from what is pending.

If the index does not say what the project is, propose it in two to four sentences, from what you
read and what the user said, and ask them to confirm it. It gives only the purpose: the problem, for
whom, and the result. Rules, numbers, concept definitions, and products stay out, so that it never
competes with the concepts. If a subject does not fit it, ask which of the two is wrong.

Propose the fewest questions that cover what they want, and ask the user to confirm them. Also ask
what the product must guarantee beyond its main flow, such as being auditable, meeting a law, or
protecting data, and record each one they confirm under `Needs` in the map. Questions and needs set
the scope: a concept that serves none of them stays out.

## 2. Find the concepts

Walk through one real use case with the user, from what triggers it to the result. At each step, ask what comes in, what is decided, by whom and how often that
changes, and what can go wrong. Then ask what happens out of the ordinary, and who or what is
treated differently.

Take the concepts from the case, and show where each one appears in it. One word that covers
several steps usually hides several concepts. If the field has a name for something, offer it and
explain it in one sentence.

A concept is anything with a meaning of its own: something people deal with, such as a loan,
or a part an application is made of, such as a driver. Keep the domain and the application in
separate subjects, so that a business rule never depends on what supports it.

| What you find | Becomes |
| --- | --- |
| Has its own identity, life cycle, or rules | Concept |
| Only describes another thing | Property |
| Something done to it | Action |
| A stage it goes through | Life cycle status |
| A condition or guarantee | Rule |
| Interchangeable ways to fulfill one role | Variants of one concept |
| A named product or technology that fulfills a role | Implementation of that concept |
| A feature, flow, or screen | Actions and rules of the concepts involved |

People name the product and mean the role. Use what you know to infer the concept behind it: ask
yourself what else could be in its place, and what all of those have in common. Do not ask the
user which role it plays: propose it, and let them confirm. For example, "when PagSeguro
processes the payment, I want to see in the panel whether it worked" gives:

| In the sentence | Becomes |
| --- | --- |
| PagSeguro | Implementation of **Payment provider**, inferred: Stripe or Mercado Pago could be in its place |
| the payment | Concept **Payment** |
| whether it worked | Life cycle statuses of Payment: approved, refused |
| when it processes | Implied: there is a time with no result yet. Ask what the panel shows then |
| the panel | A screen: not a concept |

A table or class is evidence, not a concept. Ask what unexplained names and codes mean.

If the subject is an application, also ask early what it depends on. Define the role of each
dependency as a concept, with its variants and implementations.

Show each concept in one sentence, and what was left out. Once the user confirms, create the
files as `draft`. A concept that is mentioned but has no file goes in the map as `missing`, or
under `Out of scope`.

## 3. Complete one concept at a time

- **It is being decided:** ask the user.
- **It already exists:** look it up in the code or the official documentation, and record the
  `Source`. What the code does is not always what was intended: ask before turning odd
  behavior into a rule.

Each round, update the files, show the progress, and ask at most five questions:

```text
**Progress: 1 of 4 concepts closed**
- [x] Member
- [ ] Loan (now): missing life cycle, rules
- [ ] Copy: missing relations
- [ ] Book: not started
```

- Ask only when different answers would change the file. One decision per question, with a
  concrete case.
- If an answer is vague, ask for the exact condition. If it contradicts another, resolve that
  first.
- If the user does not know, or says "leave it like that for now", record it under
  `Open questions`, to be discussed another day, and move on. Do not write it as a rule, and do
  not ask again in this conversation.

Before closing a concept, challenge it with the few likely or costly cases, within the map's
questions: what if it happens twice, late, at the limit, or stops halfway? An open case does not prevent closing.
Then show the concept in a few lines, with the
gaps you found, and ask the user to close it.

## 4. Review

When the concepts are closed, run [review-concepts](../review-concepts/SKILL.md) on the
subject. A concept becomes `active` when the user closed it and the review passed. If its
meaning changes later, it goes back to `draft`.

## Writing

- Only the title, the status, and the description are required. Add another section only if it
  helps answer a question, in the template's order.
- Keep headings, labels, statuses, and IDs (`[R1]`, `[A1]`) in English. Write the rest in the
  project's language.
- `Source` names the document and its section, or the system it came from, and nothing else: no
  decisions, values, or dates. What is undecided goes under `Open questions`, and once decided it
  becomes a rule.
- `Also known as` takes only names that people use or have used. A name that was only proposed, or
  that exists only in code, stays out.
- In each relation, say how many there are, in the project's language.
- Never reuse or renumber an ID: scenarios and code may refer to it.
