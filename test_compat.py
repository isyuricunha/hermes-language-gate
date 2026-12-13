"""Offline regression checks for the installed Hermes plugin contract."""
import importlib.util
from pathlib import Path
import unittest
from unittest.mock import patch
import tempfile
import os

spec = importlib.util.spec_from_file_location("compat_plugin", Path(__file__).with_name("__init__.py"))
plugin = importlib.util.module_from_spec(spec)
spec.loader.exec_module(plugin)

class CompatibilityTests(unittest.TestCase):
    def test_only_target_board_is_gated(self):
        with patch.dict(os.environ, {plugin.BOARD_ENV: "", "HERMES_KANBAN_BOARD": "fixture-board"}):
            self.assertIsNone(plugin._inject_policy())
        with patch.dict(os.environ, {plugin.BOARD_ENV: "fixture-board", "HERMES_KANBAN_BOARD": "other"}):
            self.assertIsNone(plugin._inject_policy())
            self.assertIsNone(plugin._transform_final("tarefa concluída"))
        with patch.dict(os.environ, {plugin.BOARD_ENV: "fixture-board", "HERMES_KANBAN_BOARD": "fixture-board"}):
            self.assertIn("context", plugin._inject_policy())
            self.assertIsNone(plugin._transform_final("Tests passed."))
            self.assertEqual(plugin._transform_final("tarefa concluída"), plugin.FALLBACK)

class ProfileTests(unittest.TestCase):
    def hooks(self, **values):
        from types import SimpleNamespace
        result = {}
        plugin.register(SimpleNamespace(get_config=values.get, register_hook=result.__setitem__))
        return result

    def test_profile_board_and_injection_are_isolated(self):
        hooks = self.hooks(board="demo", policy="Write in English.")
        with patch.dict(os.environ, {plugin.BOARD_ENV: "other", "HERMES_KANBAN_BOARD": "demo"}):
            self.assertEqual(hooks["pre_llm_call"]()["context"], "Write in English.")
            self.assertEqual(hooks["transform_llm_output"]("tarefa concluída"), plugin.FALLBACK)
        with patch.dict(os.environ, {"HERMES_KANBAN_BOARD": "other"}):
            self.assertIsNone(hooks["pre_llm_call"]())
            self.assertIsNone(hooks["transform_llm_output"]("tarefa concluída"))
