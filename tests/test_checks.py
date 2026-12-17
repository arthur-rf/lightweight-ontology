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
