# Ontology

Lightweight knowledge base in Markdown: one short file per concept, linked by relations.

## How to navigate

1. Pick a subject from the table below and open its map (`README.md`).
2. Check the map's questions and concept list to find the relevant file.
3. Open only the concept file(s) you need and follow links to related concepts instead of reading everything.

## How to use

- **`active` vs. `draft`:** treat `active` concepts as the current agreed rules (except items under `Open questions`); treat `draft` concepts as unconfirmed. When behavior may have drifted, verify against the code or `Source`.
- **Reading vs. editing:** when answering a question, read selectively (index, map, needed concepts, and links). When authoring or changing rules, read the whole subject folder to avoid contradictions.
- **Bounded context:** each subject folder defines its own vocabulary (`One term, one meaning` applies within a subject; cross-subject links qualify the subject).
- **Do not guess:** if an answer falls under `Open questions`, `missing`, `Out of scope`, or is not in the files, say so instead of inferring it.
- **Scenarios and impact:** if a subject has `scenarios/`, its rows reference concept rule IDs (`[R#]`, `[A#]`) for tests and impact checks.
- **Keep it current:** when a rule changes, update its concept, the subject map, and the scenarios that reference it. When code changes, check that it still follows the rules here.
- **Keep it thin:** add only what a question in the map needs.

## Subjects

| Subject | Covers |
| --- | --- |
| [Subject name](subject-name/README.md) | One sentence: what it covers. |
