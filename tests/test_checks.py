"""Tests for check_ontology.py and the Claude Code hook. Run: python3 -m unittest discover tests"""

import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
CHECKER = REPO / "skills/review-concepts/scripts/check_ontology.py"
HOOK = REPO / "hooks/post-edit-drift-hint.py"

VALID = {
    "s/README.md": "# S\n\n## Concepts\n\n| Concept | Status |\n| --- | --- |\n| [A](a.md) | active |\n| [B](b.md) | draft |\n",
    "s/a.md": "# A\n\n**Status:** active\n\n## Relations\n\n- has one [B](b.md)\n\n## Rules\n\n- **[R1]** It holds.\n",
    "s/b.md": "# B\n\n**Status:** draft\n\n## Relations\n\n- is of one [A](a.md)\n",
    "s/scenarios/a.md": "| Ref | Given | When | Then |\n| --- | --- | --- | --- |\n| a:R1 | x | y | z |\n",
}


def run(script, *args, text=""):
    """Run a script and return its exit code and output."""
    env = {k: v for k, v in os.environ.items() if k != "CLAUDE_PROJECT_DIR"}
    command = [sys.executable, "-B", str(script), *map(str, args)]
    result = subprocess.run(command, input=text, capture_output=True, text=True, env=env, check=False)
    return result.returncode, result.stdout + result.stderr


class Checks(unittest.TestCase):
    """Each test changes one thing in a valid ontology."""

    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)

    def write(self, changes, base="."):
        for name, text in {**VALID, **changes}.items():
            path = self.root / base / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")

    def test_valid(self):
        self.write({})
        self.assertEqual(run(CHECKER, self.root), (0, "OK\n"))
        self.assertEqual(run(CHECKER, REPO / "examples"), (0, "OK\n"))

    def test_problems(self):
        a, scenario = VALID["s/a.md"], VALID["s/scenarios/a.md"]
        problems = {
            "broken link": {"s/a.md": a + "\n[X](missing.md)\n"},
            "needs a draft or active status": {"s/a.md": a.replace("active", "done")},
            "another status": {"s/a.md": a.replace("active", "draft")},
            "not in the map": {"s/c.md": "# C\n\n**Status:** draft\n"},
            "relation back": {"s/b.md": "# B\n\n**Status:** draft\n"},
            "used twice": {"s/a.md": a + "- **[R1]** Again.\n"},
            "a:R9 does not exist": {"s/scenarios/a.md": scenario.replace("R1", "R9")},
            "t/x.md": {"t/x.md": "# X\n"},
        }
        for message, changes in problems.items():
            with self.subTest(message):
                self.setUp()
                self.write(changes)
                code, output = run(CHECKER, self.root)
                self.assertEqual(code, 1)
                self.assertIn(message, output)

    def test_unlinked(self):
        def warnings(text):
            self.setUp()
            page = "# {}\n\n**Status:** active\n\n{}\n"
            row = "| [{0}]({1}.md) | active |\n"
            self.write({
                "s/README.md": VALID["s/README.md"] + row.format("Order", "order") + row.format("Order line", "line"),
                "s/order.md": page.format("Order", "What people buy."),
                "s/line.md": page.format("Order line", text),
            })
            code, output = run(CHECKER, self.root)
            self.assertEqual(code, 0)
            return output

        self.assertIn("order.md is used without a link first in Rules", warnings("x\n\n## Rules\n\n- Two orders."))
        self.assertEqual("OK\n", warnings("One [Order](order.md), and the order again."))
        self.assertIn("first in the description", warnings("An order, then [Order](order.md)."))
        self.assertEqual("OK\n", warnings("An order line, `order`, and reorder."))

    def test_other_subject(self):
        map_, page = "# T\n\n## Concepts\n\n| [{0}]({1}.md) | active |\n", "# {}\n\n**Status:** active\n\n{}\n"
        self.write({"t/README.md": map_.format("Client", "client"), "t/client.md": page.format("Client", "It pays."),
                    "s/b.md": VALID["s/b.md"] + "\n## Rules\n\n- **[R1]** Clients pay.\n"})
        self.assertIn("t/client.md is used without a link first in Rules", run(CHECKER, self.root)[1])

    def test_code_details(self):
        a = VALID["s/a.md"]
        for text, expected in {
            "The due_date moves.": "due_date",
            "It is `PAID`.": "PAID",
            "See `dueDate`.": "dueDate",
            "The CPF, the LGPD, PagSeguro, and `paid`.": None,
            "**Source:** table tb_x, Section 2": None,
            "## Implementations\n\n- **X**: says `PAID`": None,
            "**Source:** interview, 2026-12-17": "the source has a date",
        }.items():
            with self.subTest(text):
                self.setUp()
                self.write({"s/a.md": f"{a}\n{text}\n"})
                code, output = run(CHECKER, self.root)
                self.assertEqual(code, 0)
                self.assertIn(expected, output) if expected else self.assertEqual("OK\n", output)

    def test_questions(self):
        a = VALID["s/README.md"]
        for question, opened, expected in [
            ("1. Why? → [A](a.md) R1", "", "OK\n"),
            ("1. Why? → [A](a.md) R1; open", "- **Q1** [A](a.md): which?", "OK\n"),
            ("1. Why? → [A](a.md) R1", "- **Need** [A](a.md): which?", "OK\n"),
            ("1. Why?", "", "points to no answer"),
            ("1. Why? → [A](a.md) R1, R9", "", "points to a:R9"),
            ("1. Why? → open", "", "disagree"),
            ("1. Why? → [A](a.md) R1", "- **Q1** [A](a.md): which?", "disagree"),
            ("1. Why? → [A](a.md) R1", "- **Q7** [A](a.md): which?", "blocks no question"),
            ("1. Why? → [A](a.md) R1", "- What about this?", "blocks no question"),
            ("1. Why? → open", "- **Q1** a?\n- **Q1** b?\n- **Q1** c?", "more than 2 for question 1"),
        ]:
            with self.subTest(question=question, opened=opened):
                self.setUp()
                self.write({"s/README.md": f"{a}\n## Questions\n\n{question}\n", "s/open-questions.md": f"# Open\n\n{opened}\n"})
                self.assertIn(expected, run(CHECKER, self.root)[1])
        self.write({"s/a.md": VALID["s/a.md"] + "\n## Open questions\n\n- Which?\n"})
        self.assertIn("move what is open", run(CHECKER, self.root)[1])

    def test_impact(self):
        self.write({})
        output = run(CHECKER, self.root, "--impact", "a:R1")[1]
        self.assertIn("related: b", output)
        self.assertIn("| a:R1 | x | y | z |", output)

    def test_hook(self):
        def hook(name):
            return run(HOOK, text=json.dumps({"cwd": str(self.root), "tool_input": {"file_path": name}}))[1]

        self.assertEqual(hook("app.py"), "")
        self.write({}, "ontology")
        self.assertIn("check-drift", hook("app.py"))
        self.assertEqual(hook("ontology/s/a.md"), "")
        self.write({"s/a.md": VALID["s/a.md"] + "line\n" * 60}, "ontology")
        self.assertIn("cut or split", hook("ontology/s/a.md"))


if __name__ == "__main__":
    unittest.main()
