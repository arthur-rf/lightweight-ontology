# Lightweight Ontology

A **lightweight ontology in plain Markdown**, built for both humans and LLMs to read and
navigate: **one short file per concept, all following the same template.**

> **Status:** concept under discussion. Suggestions are welcome in the issues.

## The idea

A **lightweight ontology** states what exists in a subject, how those things relate, and
which rules apply to them—in plain Markdown rather than formal OWL/RDF. The subject can
be a business domain, an application's rules, existing database tables, a framework, or an
architecture:

> A Copy has at most one active Loan at a time.

> A DbContext uses exactly one Database provider per instance.

It follows three principles:

1. **One term, one meaning.**
2. **One fact, one place.**
3. **It is done when it answers your questions**, not when the template is full.

## Structure

```text
ontology/
├── README.md          # root index and how to navigate
├── library/
│   ├── README.md      # the subject map
│   ├── book.md
│   └── loan.md
└── ef-core/
    ├── README.md      # the subject map
    ├── dbcontext.md
    └── database-provider.md
```

### How to navigate

Humans and LLMs follow the same three-step path instead of loading or indexing everything:

1. Open `ontology/README.md` to pick the subject.
2. Open `<subject>/README.md` (the map) to check the questions it covers and which concept files exist.
3. Open only the concept file(s) you need and follow links in `Relations` or inline references as needed.

The **map** of each subject lists the questions it must answer and the status of every
concept: `done`, `draft`, or `missing`, when it is mentioned but has no file yet.

Each concept uses only the sections it needs:

| Section | Answers |
| --- | --- |
| Description | What is it? |
| Also known as | What else is it called? |
| Source | Where is it defined? |
| Properties | What describes it? |
| Variants | Which kinds are interchangeable, and how do they differ? |
| Relations | What does it connect to, and how many? |
| Life cycle | How does it start, change, and end? |
| How it works | What happens, step by step, and why? |
| Rules | What is always true? |
| Actions | What can be done, by whom, and when is it refused? |
| When to use | When should I use it, and when not? |
| Example | What does it look like? |
| Open questions | What is undecided or unconfirmed? |

## Skills

The plugin provides small, composable skills that work on their own and can be combined
into larger workflows:

| Skill | Purpose |
| --- | --- |
| [`define-concepts`](skills/define-concepts/SKILL.md) | Guided interview to define concepts, subject maps, and the root index; calls `review-concepts` when a subject closes. |
| [`review-concepts`](skills/review-concepts/SKILL.md) | Independent review of a subject against [8 fixed criteria](skills/review-concepts/references/criteria.md), using another agent/model if desired or a clean-context subagent. |
| [`define-scenarios`](skills/define-scenarios/SKILL.md) | Walks edge-case and failure paths over defined concepts to produce test-ready `Given \| When \| Then` scenario tables. |

In `define-concepts`, the interview follows five steps:

1. **Target:** it agrees with you on the questions the concepts must answer.
2. **Concepts:** it breaks a need, existing tables, or a technology into concepts.
3. **Interview:** it completes one concept at a time. You decide what is new. What
   already exists comes from the code or the official documentation.
4. **Paths:** it asks about the cases the rules do not settle, such as something that
   happens twice or arrives late. If you do not know, the question is recorded.
5. **Review:** it delegates to [`review-concepts`](skills/review-concepts/SKILL.md) to
   check the files independently against the eight fixed criteria.

Every round shows what is done and what is missing:

```text
Progress: 1 of 4 concepts done
- [x] Member
- [ ] Loan (now): missing life cycle, rules
- [ ] Copy: missing relations
- [ ] Book: not started
```

You can stop at any time and run it again to continue.

Install it in Claude Code:

```text
/plugin marketplace add arthur-rf/lightweight-ontology
/plugin install ontology@lightweight-ontology
```

Then say what you need:

```text
/ontology:define-concepts people should be able to borrow books
/ontology:define-concepts explain the core concepts of EF Core
/ontology:define-concepts turn the tables in db/schema.sql into concepts
/ontology:review-concepts ontology/library
/ontology:define-scenarios ontology/library
```

You can also write the files by hand from the templates for
[the index](skills/define-concepts/assets/index.md),
[the map](skills/define-concepts/assets/map.md),
[a concept](skills/define-concepts/assets/concept.md),
[the scenarios index](skills/define-scenarios/assets/scenarios-index.md), and
[scenarios](skills/define-scenarios/assets/scenario.md).

## Examples

See the [examples overview](examples/README.md) for two independent examples showing how the same format works for different kinds of subjects:

- [`library/`](examples/library/README.md): book lending (a business/application domain), including [`scenarios/`](examples/library/scenarios/README.md) generated in the `define-scenarios` format.
- [`ef-core/`](examples/ef-core/README.md): EF Core 10 (a technical framework and its abstractions).

## Other agents

Every skill under `skills/` follows the open [Agent Skills](https://agentskills.io/specification)
format with no agent-specific tool calls or Claude lock-in. Only `.claude-plugin/` is
specific to Claude Code, the first harness packaged here. Supporting another agent
(such as Cursor via `.cursor-plugin/`, Codex, OpenCode, or copying `skills/` into
`.agents/skills/`) only requires a thin harness adapter—no changes to the skills
themselves.

## Credits

The interview style is inspired by
[grill-me](https://github.com/mattpocock/skills) by Matt Pocock.

## License

[MIT](LICENSE)
