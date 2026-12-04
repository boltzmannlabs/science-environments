import math
import unittest

from science_envs.contracts import ValidationError, VerificationResult
from science_envs.rewards import aggregate


def result(reward=1.0, success=True):
    return VerificationResult("completed", reward, success, {}, ())


class AggregationTests(unittest.TestCase):
    def test_weighted_mean_and_success(self):
        verdict = aggregate({"accuracy": 3, "report": 1},
                            {"accuracy": result(), "report": result(0.2, False)})
        self.assertAlmostEqual(0.8, verdict.reward)
        self.assertFalse(verdict.success)
        self.assertEqual(1, verdict.metrics["coverage"])

    def test_missing_low_scoring_artifact_cannot_increase_reward(self):
        weights = {"accuracy": 3, "report": 1}
        full = aggregate(weights, {"accuracy": result(), "report": result(0.2, False)})
        missing = aggregate(weights, {"accuracy": result()})
        self.assertAlmostEqual(0.75, missing.reward)
        self.assertLess(missing.reward, full.reward)
        self.assertEqual(0.5, missing.metrics["coverage"])
        self.assertEqual(0.75, missing.metrics["weighted_coverage"])
        self.assertIn("missing_component:report", missing.reason_codes)
        self.assertFalse(missing.success)

    def test_no_results_receives_zero_not_nan(self):
        verdict = aggregate({"accuracy": 1}, {})
        self.assertEqual(0, verdict.reward)
        self.assertEqual(0, verdict.metrics["coverage"])
        self.assertFalse(verdict.success)

    def test_missing_and_failed_required_gates(self):
        weights = {"integrity": 1, "accuracy": 9}
        for returned in ({"accuracy": result()},
                         {"accuracy": result(), "integrity": result(0.9, False)}):
            with self.subTest(returned=returned):
                verdict = aggregate(weights, returned, required=["integrity"])
                self.assertEqual(0, verdict.reward)
                self.assertIn("required_component_failed:integrity", verdict.reason_codes)
        success = aggregate(weights, {"accuracy": result(), "integrity": result()}, required=("integrity",))
        self.assertTrue(success.success)

    def test_any_verifier_error_invalidates_episode(self):
        verdict = aggregate(
            {"accuracy": 9, "report": 1},
            {"accuracy": result(), "report": VerificationResult("error", None, False, {}, ("timeout",))},
        )
        self.assertEqual("error", verdict.status)
        self.assertIsNone(verdict.reward)
        self.assertIn("verifier_error:report", verdict.reason_codes)

    def test_invalid_submission_contributes_zero(self):
        verdict = aggregate({"a": 1, "b": 1}, {
            "a": result(),
            "b": VerificationResult("invalid_submission", 0, False, {}, ("schema",)),
        })
        self.assertEqual(0.5, verdict.reward)
        self.assertFalse(verdict.success)

    def test_huge_finite_weights_do_not_overflow(self):
        verdict = aggregate({"a": 1e308, "b": 1e308}, {"a": result(), "b": result(0, False)})
        self.assertEqual(0.5, verdict.reward)
        self.assertTrue(math.isfinite(verdict.reward))

    def test_invalid_configuration(self):
        for weights in ({}, [], {"": 1}, {1: 1}, {"a": 0}, {"a": -1},
                        {"a": True}, {"a": "1"}, {"a": float("nan")},
                        {"a": float("inf")}, {"a": 10 ** 1000}):
            with self.subTest(weights=weights), self.assertRaises(ValidationError):
                aggregate(weights, {})
        for returned in ([], {"unknown": result()}, {"a": None}, {"a": result().to_dict()}):
            with self.subTest(returned=returned), self.assertRaises(ValidationError):
                aggregate({"a": 1}, returned)
        for required in ("a", b"a", {"a"}, None, [None], [True], ["unknown"], ["a", "a"]):
            with self.subTest(required=required), self.assertRaises(ValidationError):
                aggregate({"a": 1}, {}, required=required)


if __name__ == "__main__":
    unittest.main()
