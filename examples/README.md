# Examples

Two independent examples. Many products need both kinds: the business rules, and the code
concepts strong enough to support them.

| Example | Kind | Covers |
| --- | --- | --- |
| [`library/`](library/README.md) | Business domain | Borrowing books, with [`scenarios/`](library/scenarios/README.md) from `define-scenarios`. |
| [`file-storage/`](file-storage/README.md) | Framework and infrastructure | One contract with interchangeable drivers, as in a database or storage abstraction. |

In a real project, `ontology/README.md` follows
[the index template](../skills/define-concepts/assets/index.md).

## When a rule changes

To change the limit of five loans, first list what depends on that rule:

```bash
python3 skills/review-concepts/scripts/check_ontology.py examples --impact loan:A1
```

Code and tests can carry the rule's ID, as in `// ontology: loan:A1`. Add `--code <dir>` to
list them too.
