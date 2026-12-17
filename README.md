# Lightweight Ontology

A **lightweight ontology of concepts in plain Markdown**, for people and LLMs: one short file
per concept, all following the same template.

> **Status:** experimental. Suggestions are welcome in the issues.

## The idea

An ontology states what exists in a subject, how those things relate, and which rules apply to
them. This one uses plain Markdown instead of formal OWL/RDF. It covers business domains, and
also the application concepts that support them, such as a solution that plugs into several drivers.

> A copy has at most one active loan at a time.

> The application calls only the storage, never a driver.

Its purpose is to extract the concepts behind what people say. The business says "PagSeguro"; the
concept is a payment provider, and PagSeguro is the one that implements it today. Whether the code
follows that separation is up to whoever writes it, but `check-drift` asks them to say so on
purpose, and the ontology always shows it.

It has two hearts. The first is the **interview**: you know the subject, often without having
put it into words, and the skill starts from a real use case and draws the concepts out of it
with you. It suggests ways to define them, but you decide, and it never invents: what you
cannot answer yet is a gap in the business or in a definition, and finding it is part of the
result.

The second is the **thin layer**: the least that answers the questions you chose and meets the needs
you declared, such as being auditable. What changes
no decision stays out, and a subject that is correct but heavier than it needs to be does not
pass the review.

## Structure

```text
ontology/
├── README.md          # what the project is, how to navigate, and the subjects
└── library/           # one folder per subject
    ├── README.md      # the map: questions and the rules that answer them, needs, and concepts
    ├── book.md        # one file per concept
    ├── loan.md
    ├── open-questions.md  # only what still blocks an answer
    └── scenarios/     # optional: cases to test
        └── loan.md
```

To answer a question, open the index, then the map, then only the concepts you need. A concept
is `draft` until the user agrees with it and the review passes; then it is `active`. One that is
mentioned but has no file yet is `missing`.

Each concept uses only the sections it needs:

| Section | Answers |
| --- | --- |
| Description | What is it, and what sets it apart? |
| Also known as | What else is it called? |
| Source | Where is it defined? |
| Properties | What describes it? |
| Variants | Which kinds are interchangeable, and how do they differ? |
| Implementations | Which real products or technologies fulfill it? |
| Relations | What does it connect to, and how many? |
| How it works | What happens, step by step, and why? |
| What it does | What does it do, or what happens to it, and under which rules (`[R1]`)? |
| When to use | When should it be used, and when not? |
| Example | What does it look like? |

## Skills

| Skill | Purpose |
| --- | --- |
| [`define-concepts`](skills/define-concepts/SKILL.md) | Interviews you until the concepts answer your questions. |
| [`review-concepts`](skills/review-concepts/SKILL.md) | Independent review: what to cut first, then what is ambiguous or contradictory. |
| [`define-scenarios`](skills/define-scenarios/SKILL.md) | Turns the rules into cases to test, and exposes the ones nobody decided. |
| [`check-drift`](skills/check-drift/SKILL.md) | Compares a code change with the ontology, in both directions. |

Install in Claude Code:

```text
/plugin marketplace add arthur-rf/lightweight-ontology
/plugin install ontology@lightweight-ontology
```

Usage:

```text
/ontology:define-concepts people should be able to borrow books
/ontology:define-concepts explain how our storage drivers work
/ontology:review-concepts ontology/library
/ontology:define-scenarios ontology/library
/ontology:check-drift
```

Templates for authoring by hand:
[index](skills/define-concepts/assets/index.md),
[subject map](skills/define-concepts/assets/map.md),
[concept](skills/define-concepts/assets/concept.md),
[open questions](skills/define-concepts/assets/open-questions.md), and
[scenarios](skills/define-scenarios/assets/scenario.md).

## Checks

[`check_ontology.py`](skills/review-concepts/scripts/check_ontology.py) checks that the files
fit together: links, statuses, relations on both sides, and the rules that scenarios refer to.
It also warns when a concept is used before it is linked, when a name looks like code, when a source
has a date, when a question in the map points to no answer, when an open question blocks nothing, or
when a subject or a concept gets too big, and `--impact` lists what depends on a
rule. It needs Python 3.9 or later.

```bash
python3 skills/review-concepts/scripts/check_ontology.py <project>/ontology
python3 skills/review-concepts/scripts/check_ontology.py <project>/ontology --impact loan:R1
```

It does not know whether a rule is right. `review-concepts` and `check-drift` read the content,
and they help a review; they do not guarantee that code and ontology agree.

In projects with an `ontology/` folder, a [Claude Code hook](hooks/hooks.json) runs this check
on each ontology file that Claude edits, and reminds Claude once per session to run
`check-drift`. It never blocks.

## Examples

- [`library/`](examples/library/README.md): a business domain, with
  [scenarios](examples/library/scenarios/loan.md).
- [`file-storage/`](examples/file-storage/README.md): a framework and infrastructure
  concept, with interchangeable drivers.

## Other agents

The skills follow the open [Agent Skills](https://agentskills.io/specification) format and use
nothing specific to Claude. Copy the whole `skills/` folder, because the skills use each
other's files. Only Claude Code is packaged and tested here; `.claude-plugin/` and `hooks/`
are specific to it.

## Credits

The interview style is inspired by
[grill-me](https://github.com/mattpocock/skills) by Matt Pocock.

## License

[MIT](LICENSE)
