# Examples

These are **two independent examples** created with `define-concepts`. They are not part of the same project—they exist to show that the same lightweight format works for different kinds of subjects:

| Example | Kind | Covers |
| --- | --- | --- |
| [`library/`](library/README.md) | Business / application domain (book lending) | Rules decided for a book-lending system: borrowing, due dates, renewals, returns, and loss, plus [`scenarios/`](library/scenarios/README.md) produced with `define-scenarios`. |
| [`ef-core/`](ef-core/README.md) | Technical framework & abstractions | Existing EF Core 10 concepts and rules documented from official sources (`DbContext`, `Entity`, `Change tracker`, `Query`, `Database provider`, `Migration`). |

In a real project, `ontology/README.md` follows [the index template](../skills/define-concepts/assets/index.md) to explain how to navigate and use that project's own subjects.
