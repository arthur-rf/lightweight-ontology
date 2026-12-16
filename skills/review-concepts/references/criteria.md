# Review criteria

Act as a critical Staff Software Engineer reading this subject for the first time. Challenge
every concept, boundary, and rule—make sure the concepts actually make sense, stay a thin
layer, and leave no ambiguity. Use only the subject's map (`README.md`) and concept files
(`*.md` directly in the subject folder, excluding `scenarios/`), not what you know about
the topic. Do not edit anything.

| Criterion | Passes when |
| --- | --- |
| **Defined** | The description says what the concept is and what sets it apart from the closest one, without relying on its own name. |
| **One meaning** | Each term means one thing in every file, and each thing has one name. Other names appear only under `Also known as`. |
| **Exact** | Each rule is either true or false for any case. No "usually", "may", "some", or "etc." An exception is in the same sentence as its rule. |
| **Brief** | Thin layer: removing any concept, section, or sentence would lose an answer to the map's questions. No tutorials, implementation details, or concepts that belong as a property or status. |
| **Stated once** | Each fact is in one file. Only relations appear on both sides. |
| **Consistent** | No two statements contradict each other, and both sides of a relation agree on how many. |
| **Supported** | What already exists has a `Source`. Interpretations are marked as such. |
| **Complete** | The files answer every question in the map, and every concept they mention is in the map. |

An item under `Open questions` is not a failure. Report only what could lead a reader to a
wrong answer, or to two different ones. Do not report matters of taste.

Return:

1. `PASS` or `FAIL` for each criterion.
2. For each failure: the file, the exact sentence, why it fails, and the shortest fix. Say
   whether the fix changes the meaning.
3. The answer to each question in the map, with its file, or "not in the files".
