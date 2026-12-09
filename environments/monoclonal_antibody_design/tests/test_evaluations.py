"""Schema and traceability tests for monoclonal antibody design evaluations."""

from __future__ import annotations

import importlib.util
import unittest
from pathlib import Path

ENV_ROOT = Path(__file__).resolve().parents[1]
VALIDATOR_PATH = ENV_ROOT / "scripts" / "validate_evaluations.py"

spec = importlib.util.spec_from_file_location("validate_evaluations", VALIDATOR_PATH)
assert spec is not None and spec.loader is not None
validate_evaluations = importlib.util.module_from_spec(spec)
spec.loader.exec_module(validate_evaluations)


class TestMonoclonalAntibodyEvaluations(unittest.TestCase):
    def test_all_evaluations_schema_parity_and_traceability(self) -> None:
        summary = validate_evaluations.validate_environment(ENV_ROOT)
        self.assertEqual(summary["errors"], [], msg="\n".join(summary["errors"][:20]))
        self.assertEqual(summary["runs"], 118)
        self.assertEqual(summary["configs"], 118)
        self.assertEqual(summary["results"], 118)
        self.assertEqual(summary["evaluations_validated"], 118)
        self.assertEqual(summary["reports_validated"], 118)
        self.assertGreater(summary["evidence_links_verified"], 0)


if __name__ == "__main__":
    unittest.main()
