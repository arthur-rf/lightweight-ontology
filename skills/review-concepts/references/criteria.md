# Review criteria

Act as a critical Staff Software Engineer reading this subject for the first time. Your first
job is to hold complexity back: the ontology is a **thin layer**, and everything in it must
earn its place. Your second job is to find what is ambiguous or wrong in what remains. Use
only the subject's map (`README.md`), concept files, and `scenarios/` (if present), not
what you know about the topic. Do not edit anything.

| Criterion | Passes when |
| --- | --- |
| **Thin** | Nothing can be cut or merged without losing an answer to the map's questions. See [the thin test](#the-thin-test). |
| **Defined** | The description says what the concept is and what sets it apart from the closest one, without relying on its own name. |
| **Pure** | Names, descriptions, and rules stay true if the product or technology behind them is swapped. A product appears only under `Implementations`, `Source`, or `Open questions`, unless the subject is the product itself. |
| **One meaning** | Within this subject folder, each term means one thing in every file, and each thing has one name. Aliases appear only under `Also known as`. |
| **Exact** | Every rule, transition, and action states the conditions that change its outcome (no unqualified "usually", "may", "etc.", "can", or "by default"). |
| **Explicit** | No answer to the map's questions depends on a concept, condition, or relation that the reader has to infer. For each one, say what is implied, where, and what to ask the user to make it explicit. |
| **Stated once** | Each fact is in one concept file. Only relations appear on both sides. Scenarios link to rule IDs (`[R#]`, `[A#]`) and add no new rules. |
| **Consistent** | No two statements contradict each other across concepts and `scenarios/`, and both sides of a relation agree on how many. |
| **Supported** | What already exists has a `Source`. Interpretations, and behavior observed in code but not confirmed as intended, are marked as such. |
| **Complete** | The files answer every question in the map, and every concept they mention is in the map. |

## The thin test

Try to remove each item. If every question in the map still has the same answer, it fails:

- **Concept:** no identity, rules, or life cycle of its own, and no question or relation
  needs it. Make it a property or status, or drop it. Having a single implementation is never
  a reason to cut a concept or to merge it into the product.
- **Rule or action:** repeats another one, states the obvious, or describes how the code
  works instead of what is true.
- **Detail:** precision that changes no decision in this subject.
- **Sentence:** a shorter one says the same thing.
- **Question in the map:** nobody needs the answer. Cutting it cuts what only it needed.
- **Scenario:** same condition, rule, and outcome as another row. Two reasons for the same
  refusal are two conditions.

Fail **Thin** only for a clear cut. If you hesitate, or if the cut would leave a case with
serious consequences undecided, such as a failure halfway, keep the item and list it as
"optional". Thin means nothing spare, not nothing safe.

## Limits of the review

- A fix must not grow the subject when a cut, a merge, or a shorter sentence solves it.
- A gap outside the map's questions is not a failure. List at most three, only those with
  serious consequences, as questions for the user. Never as text to add.
- An item under `Open questions`, or a scenario ending in `open`, is not a failure, unless
  another section already decides it. An `Assumed:` entry is fine: it marks a rule that the
  user still has to confirm.
- Report only what could lead a reader to a wrong answer, or what can be cut. No matters of
  taste.

## Return

1. `PASS` or `FAIL` for each criterion.
2. **Cut list:** what to remove, merge, or shorten, with the file, marking each as "clear" or
   "optional". Write "nothing to cut" if
   that is the case.
3. For each other failure: the file, the exact sentence or row, why it fails, and the
   shortest fix. Say whether the fix changes the meaning.
4. The answer to each question in the map, with its file, or "not in the files".
5. Gaps outside the map, if any, as questions.
