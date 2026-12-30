"""Prove that check.py catches each kind of mismatch.

Run: python scripts/test_check.py
"""
import shutil
import tempfile
import unittest
from pathlib import Path

from check import problems

ROOT = Path(__file__).resolve().parent.parent

# file, text to replace, replacement, words the problem must contain
BREAKS = [
    ("SKILL.md", "Real rest with an end date", "A nap", "SKILL.md: table row"),
    ("PROMPT.md", "Treating it as a failure", "Worrying", "PROMPT.md: table row"),
    ("PROMPT.md", "Do not diagnose them.", "", "Step 1 differs"),
    ("PROMPT.md", "questions 2, 3 and 4", "questions 2 and 3", "Step 2 differs"),
    ("SKILL.md", "https://findahelpline.com", "a website", "no helpline address"),
    ("SKILL.md", "license:", "when_to_use:", "rejects these header keys"),
    ("SKILL.md", "name: creative-rekindle", "name: Creative_Rekindle", "name must be"),
    ("SKILL.md", "description: ", "description: " + "x" * 1024, "1 to 1024"),
    ("causes/afraid.md", "](../SAFETY.md)", "](../README.md)", "no link to SAFETY.md"),
    ("causes/afraid.md", "first_move: ", "first: ", "header lacks first_move"),
    ("causes/outgrown.md", "makes_worse: Repeating", "makes_worse: Redoing", "outgrown card does not match makes_worse"),
    ("cards/cards.html", "Call your local emergency number", "Call", "lacks the safety lines"),
    ("cards/cards.html", "<strong>Afraid</strong>", "<strong>Fallow</strong>", "self-check card does not match looks_like"),
    ("SKILL.md", "license: CC-BY-4.0", "hooks:\n  - x", "rejects these header keys"),
    ("SKILL.md", "give no creative exercise", "avoid exercises", "lacks the no-exercise rule"),
    ("PROMPT.md", "20 minutes or less", "an hour or less", "Step 4 differs"),
    ("causes/afraid.md", "**Make something", "**Do something", "body does not match first_move"),
    ("README.md", "Is it only this work", "Is it this", "lacks the flat-life question"),
    ("README.md", "](causes/afraid.md)", "](causes/fallow.md)", "README.md: does not match looks_like"),
    ("README.md", "Sees exactly how far", "Sees how far", "README.md: does not match looks_like"),
    ("SKILL.md", "| Pull test, What if", "| Pull test, Guesswork", "unknown tool Guesswork"),
    ("PROMPT.md", "| Pull test, What if", "| What if, Pull test", "tool table differs"),
    ("PROMPT.md", "use no tool at all", "be careful", "Thinking tools differs"),
    ("PROMPT.md", "- **Inversion:**", "- **Backwards:**", "tool list differs"),
    ("tools/random-prompts.md", "Make it kinder.", "Make it nicer.", "prompts card lacks"),
    ("cards/cards.html", "Halve it until", "Shrink it until", "tools card does not match"),
    ("PROMPT.md", "Never send it for them", "Send it for them", "Sharing the result differs"),
    ("scripts/results-form.gs", "'Afraid'", "'Scared'", "does not list the cause Afraid"),
    ("scripts/results-form.gs", "addMultipleChoiceItem", "addTextItem", "must not let people type"),
    ("PROMPT.md", "| I have too many ideas | Pull test |", "| I have too many ideas | SCAMPER |", "table of what someone might say differs"),
    ("SKILL.md", "| It feels too big | Make it smaller |", "| It feels too big | Guesswork |", "unknown tool Guesswork in the table"),
    ("README.md", "](SAFETY.md)", "](SAFE.md)", "broken link SAFE.md"),
]


class CheckTest(unittest.TestCase):
    def test_repo_is_clean(self):
        self.assertEqual(problems(ROOT), [])

    def test_each_break_is_caught(self):
        for name, old, new, expected in BREAKS:
            with self.subTest(expected), tempfile.TemporaryDirectory() as tmp:
                copy = Path(tmp) / "repo"
                shutil.copytree(ROOT, copy, ignore=shutil.ignore_patterns(".git", "results", "dist"))
                text = (copy / name).read_text(encoding="utf-8")
                self.assertIn(old, text)
                (copy / name).write_text(text.replace(old, new), encoding="utf-8")
                self.assertTrue(any(expected in p for p in problems(copy)), problems(copy))


if __name__ == "__main__":
    unittest.main()
