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
  holds the questions and where each one is answered, the needs, and the status of each concept.
- `<subject>/<concept>.md`: one file per concept, from
  [the concept template](assets/concept.md). Only what is decided goes in it.
- `<subject>/open-questions.md`: what is undecided, from
  [its template](assets/open-questions.md). The file, and its link in the map,
  exist only while there is something in it.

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
  it stays unclear, see [what becomes an open question](#what-becomes-an-open-question). If it changes no answer to the map's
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
  assume something, write the rule and list it as assumed in
  `open-questions.md`.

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
| Something it does, or that happens to it | Rule, in the concept that acts |
| A stage it goes through | Status, and a rule for each change |
| A condition or guarantee | Rule |
| Interchangeable ways to fulfill one role | Variants of one concept |
| A named product or technology that fulfills a role | Implementation of that concept |
| A feature, flow, or screen | Rules of the concepts involved |

People name the product and mean the role. Use what you know to infer the concept behind it: ask
yourself what else could be in its place, and what all of those have in common. Do not ask the
user which role it plays: propose it, and let them confirm. For example, "when PagSeguro
processes the payment, I want to see in the panel whether it worked" gives:

| In the sentence | Becomes |
| --- | --- |
| PagSeguro | Implementation of **Payment provider**, inferred: Stripe or Mercado Pago could be in its place |
| the payment | Concept **Payment** |
| whether it worked | Statuses of Payment: approved, refused |
| when it processes | Implied: there is a time with no result yet. Ask what the panel shows then |
| the panel | A screen: not a concept |

The same goes for the means by which something is done, not only for brands: a card at the gym's
turnstile is a variant of **Identification**, because a face or a fingerprint could be in its place.
Extract the role even if the case has only one means. "The rule would be the same with another one" is
the sign that there is a role, never a reason to leave it out. Means that do different things are
different concepts: a card says who the student is, while a release by the front desk lets someone in
despite a rule or a failure.

A table or class is evidence, not a concept. Ask what unexplained names and codes mean.

If the subject is an application, also ask early what it depends on. Define the role of each
dependency as a concept, with its variants and implementations.

Show each concept in one sentence, with what it does, and what was left out. A concept that only
repeats what another one does is usually not needed, unless it is a role that something in the case
fulfills. Once the user confirms, create the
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
- [ ] Loan (now): missing when it ends
- [ ] Copy: missing relations
- [ ] Book: not started
```

- Ask only when different answers would change the file. One decision per question, with a
  concrete case.
- If an answer is vague, ask for the exact condition. If it contradicts another, resolve that
  first.
- If the user does not know, or says "leave it like that for now", do not write it as a rule, do not
  ask again in this conversation, and move on. Whether it is recorded depends on the next section.

Before closing a concept, challenge it with the few likely or costly cases, within the map's
questions: what if it happens twice, late, at the limit, or stops halfway? An open case does not prevent closing.
A case is a reason to think, not something to write down.
Then show the concept in a few lines, with the
gaps you found, and ask the user to close it.

### What becomes an open question

Confront each doubt with the map, yours and the user's, before writing it:

1. **The rules already answer it**, even if the answer is uncomfortable: it is not open. Drop it.
2. **Without it, a question or a need of the map has no answer even for the usual case:** write one
   line in `open-questions.md`, starting with the question it blocks (`Q2`) or with `Need`.
3. **It is something new**, such as an exception, a rare case, or a detail that the usual case does
   not need: do not write it. Mention it once in the conversation, and ask whether it
   should become a question of the map. If not, it is gone.

One decision per line, in one short sentence, and at most two per question of the map: with more, keep
the two that decide the most, and treat the rest as new. When it is answered, write the rule and delete the line.

## 4. Review

When the concepts are closed, run [review-concepts](../review-concepts/SKILL.md) on the
subject. A concept becomes `active` when the user closed it and the review passed. If its
meaning changes later, it goes back to `draft`.

## Writing

- Only the title, the status, and the description are required. Add another section only if it
  helps answer a question, in the template's order.
- **A concept reads as a story about it.** Whoever reads the file from top to bottom must learn who or
  what it is, what it does, and under which conditions:
  - Under `What it does`, group the rules by what the concept does, or by what happens to it if it
    does not act. Each group title is a verb ("Enters the gym", "Expires"), in the order in which
    things happen, with what always holds at the end.
  - Each rule is one short, complete sentence whose subject is who acts: "The student enters when no
    fee is overdue", never "Allowed when no fee is overdue". It makes sense when read alone.
  - A rule lives with who acts: entering belongs to Student, not to Entry. If who acts has no file,
    it goes in the concept acted on, still with who acts as the subject. The other concept only says
    what changes in itself.
  - Someone who acts has in their file everything they do in the case, not only what has a
    restriction: the student pays the fee and enters the gym. What paying changes is said in Fee.
  - Only who can act is the subject of an action. A ticket does not notify anyone: "The technician
    on duty is notified when the ticket is opened".
  - A change of status and a limit are rules too. Each is said once.
  - Leave `What it does` out when it would only repeat the description or a rule of another concept.
- In the map, each question points to the rules that answer it, with `→`. If they are not enough, it
  also says `open`.
- If a shorter text gives the same answer, use it. Add an example only when the rules are not enough.
- Keep section headings, labels, statuses, and IDs (`[R1]`) in English, but not the titles of the
  groups of rules. Write the rest in the
  project's language.
- `Source` names the document and its section, or the system it came from, and nothing else: no
  decisions, values, or dates. What is undecided goes to `open-questions.md`, and once decided it
  becomes a rule.
- `Also known as` takes only names that people use or have used. A name that was only proposed, or
  that exists only in code, stays out.
- In each relation, say how many there are, in the project's language.
- Never reuse or renumber an ID: scenarios and code may refer to it.
