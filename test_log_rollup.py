import json
import subprocess
import sys
import unittest
from pathlib import Path

from log_rollup import rollup


class RollupTests(unittest.TestCase):
    def test_normalization_and_invalid_lines(self):
        self.assertEqual(
            rollup(['{"level":"warning"}', '{"level":"WARN"}', 'null', '{', '  ']),
            {"levels": {"UNKNOWN": 1, "WARN": 2}, "invalid_lines": 1},
        )

    def test_strict_stdin(self):
        result = subprocess.run(
            [sys.executable, "-B", "log_rollup.py", "-", "--strict"],
            cwd=Path(__file__).parent, input='{"level":"error"}\n{\n',
            text=True, capture_output=True,
        )
        self.assertEqual(result.returncode, 1)
        self.assertEqual(json.loads(result.stdout), {
            "levels": {"ERROR": 1}, "invalid_lines": 1,
        })

    def test_empty(self):
        self.assertEqual(rollup([]), {"levels": {}, "invalid_lines": 0})
