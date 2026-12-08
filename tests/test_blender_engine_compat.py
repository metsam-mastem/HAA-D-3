"""Regression tests for Blender Eevee engine discovery."""
import sys
import unittest
from pathlib import Path

BLENDER_ADAPTER = Path(__file__).parents[1] / "adapters" / "blender"
sys.path.insert(0, str(BLENDER_ADAPTER))

from engine_compat import eevee_engine_for_version


class BlenderEngineCompatibilityTests(unittest.TestCase):
    def test_blender_5_falls_back_when_eevee_next_is_not_exposed(self):
        available = ("BLENDER_EEVEE", "BLENDER_WORKBENCH", "CYCLES")
        self.assertEqual(
            eevee_engine_for_version((5, 0, 1), available),
            "BLENDER_EEVEE",
        )

    def test_prefers_eevee_next_when_available(self):
        available = ("BLENDER_EEVEE_NEXT", "BLENDER_EEVEE", "CYCLES")
        self.assertEqual(
            eevee_engine_for_version((4, 2, 0), available),
            "BLENDER_EEVEE_NEXT",
        )

    def test_fails_clearly_when_no_eevee_engine_is_available(self):
        with self.assertRaisesRegex(RuntimeError, "No supported Eevee engine"):
            eevee_engine_for_version((5, 0, 1), ("BLENDER_WORKBENCH", "CYCLES"))


if __name__ == "__main__":
    unittest.main()
