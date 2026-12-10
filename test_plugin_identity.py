"""Keep the installed ID and documented lifecycle aligned with the repository."""
import re
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parent
class PluginIdentityTests(unittest.TestCase):
    def test_canonical_id_and_commands(self):
        manifest = (ROOT / "plugin.yaml").read_text()
        self.assertEqual(re.search(r"^name:\s*(\S+)", manifest, re.M).group(1), "language-gate")
        readme = (ROOT / "README.md").read_text()
        self.assertIn("hermes plugins install isyuricunha/hermes-language-gate ", readme)
        for verb in ("doctor", "update", "disable"):
            self.assertIn(f"hermes plugins {verb} language-gate", readme)
