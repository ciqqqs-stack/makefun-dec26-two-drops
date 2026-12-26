import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import main

HERE = Path(__file__).resolve().parent


class TestEntry(unittest.TestCase):
    def test_line_limits(self):
        self.assertTrue(1 <= len(main.LINE) <= 180)
        self.assertNotIn("\n", main.LINE)
        self.assertEqual(main.LINE.strip(), main.LINE)

    def test_validate(self):
        self.assertEqual(main.validate(main.LINE), main.LINE)
        self.assertEqual(main.validate("x" * main.MAX_CHARS),
                         "x" * main.MAX_CHARS)
        for bad in ["", "   ", "a\nb", "a\rb", " padded", "padded ",
                    "x" * (main.MAX_CHARS + 1), None, 42]:
            with self.subTest(bad=bad):
                with self.assertRaises(ValueError):
                    main.validate(bad)
        with self.assertRaisesRegex(
                ValueError, rf"{main.MAX_CHARS + 1} characters; "
                            rf"limit is {main.MAX_CHARS}"):
            main.validate("x" * (main.MAX_CHARS + 1))

    def test_writes_entry_txt(self):
        with tempfile.TemporaryDirectory() as tmp:
            env = {**os.environ, "MAKEFUN_OUTPUT_DIR": tmp}
            result = subprocess.run(
                [sys.executable, "-P", "-s", "main.py"],
                cwd=HERE, env=env, capture_output=True, text=True,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            text = (Path(tmp) / "entry.txt").read_text(encoding="utf-8")
            lines = text.splitlines()
            self.assertEqual(len(lines), 1)
            self.assertEqual(lines[0], main.LINE)
            self.assertTrue(1 <= len(lines[0]) <= 180)


if __name__ == "__main__":
    unittest.main()
