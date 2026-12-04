import hashlib
import json
import unittest
from dataclasses import FrozenInstanceError

from science_envs.contracts import (
    TaskManifest, ValidationError, VerificationResult, canonical_sha256,
)


def manifest_data():
    return {
        "schema_version": 1,
        "environment_id": "measurement",
        "task_id": "TASK-001",
        "task_version": "1.0",
        "instance_id": "instance-1",
        "family_id": "linear-calibration",
        "source_group_id": "synthetic-calibration:v1:group-1",
        "split": "train",
        "input_sha256": "a" * 64,
        "verifier_id": "calibration",
        "verifier_version": "1.0",
        "evidence_type": "synthetic",
        "dataset_license": "MIT",
    }


class ManifestTests(unittest.TestCase):
    def test_json_roundtrip_and_immutable_identity(self):
        manifest = TaskManifest.from_dict(manifest_data())
        self.assertEqual(manifest_data(), manifest.to_dict())
        self.assertEqual(manifest, TaskManifest.from_dict(json.loads(json.dumps(manifest.to_dict()))))
        with self.assertRaises(FrozenInstanceError):
            manifest.split = "test"

    def test_missing_unknown_and_malformed_fields(self):
        bad = [None, [], {1: "value"}, {**manifest_data(), "hidden_answer": 42}]
        missing = manifest_data()
        del missing["source_group_id"]
        bad.append(missing)
        for field, value in (
            ("schema_version", True), ("schema_version", 1.0),
            ("schema_version", 2), ("split", "validation"),
            ("task_version", 1), ("instance_id", "  "),
            ("input_sha256", "A" * 64), ("input_sha256", "a" * 63),
            ("evidence_type", "validated"), ("dataset_license", None),
        ):
            bad.append({**manifest_data(), field: value})
        for item in bad:
            with self.subTest(item=item), self.assertRaises(ValidationError):
                TaskManifest.from_dict(item)

    def test_direct_construction_also_validates(self):
        with self.assertRaises(ValidationError):
            TaskManifest(**{**manifest_data(), "schema_version": True})


class VerificationTests(unittest.TestCase):
    def valid(self, **overrides):
        return dict(status="completed", reward=0.8, success=True,
                    metrics={"error": 0.1}, reason_codes=[], **overrides)

    def test_roundtrip_and_defensive_copy(self):
        source = self.valid()
        result = VerificationResult.from_dict(source)
        source["metrics"]["error"] = 999
        source["reason_codes"].append("changed")
        self.assertEqual(0.1, result.metrics["error"])
        self.assertEqual((), result.reason_codes)
        self.assertEqual(result, VerificationResult.from_dict(result.to_dict()))
        exported = result.to_dict()
        exported["metrics"]["error"] = 999
        self.assertEqual(0.1, result.metrics["error"])
        with self.assertRaises(TypeError):
            result.metrics["error"] = 7

    def test_error_is_not_zero_reward(self):
        result = VerificationResult("error", None, False, {}, ("timeout",))
        self.assertIsNone(result.reward)
        for reward, success in ((0, False), (None, True)):
            with self.assertRaises(ValidationError):
                VerificationResult("error", reward, success, {}, ())

    def test_invalid_submission_requires_zero_and_failure(self):
        VerificationResult("invalid_submission", 0, False, {}, ("missing_output",))
        for reward, success in ((0.1, False), (0, True), (None, False)):
            with self.assertRaises(ValidationError):
                VerificationResult("invalid_submission", reward, success, {}, ())

    def test_invalid_numeric_values_and_shapes(self):
        bad = []
        for value in (True, False, float("nan"), float("inf"), -float("inf"),
                      -0.1, 1.1, "1", None, 10 ** 1000):
            bad.append({**self.valid(), "reward": value})
        for value in (True, float("nan"), float("inf"), "0.1", None):
            bad.append({**self.valid(), "metrics": {"error": value}})
        for field, value in (("metrics", []), ("metrics", {"": 1}),
                             ("success", 1), ("reason_codes", "error"),
                             ("reason_codes", [""]), ("status", [])):
            bad.append({**self.valid(), field: value})
        bad.append({**self.valid(), "unknown": True})
        for item in bad:
            with self.subTest(item=item), self.assertRaises(ValidationError):
                VerificationResult.from_dict(item)


class CanonicalHashTests(unittest.TestCase):
    def test_keys_ordered_and_known_encoding(self):
        self.assertEqual(canonical_sha256({"b": 2, "a": 1}),
                         hashlib.sha256(b'{"a":1,"b":2}').hexdigest())
        self.assertEqual(canonical_sha256({"b": 2, "a": 1}),
                         canonical_sha256({"a": 1, "b": 2}))
        self.assertNotEqual(canonical_sha256(1), canonical_sha256(1.0))

    def test_reject_non_json_values(self):
        cycle = []
        cycle.append(cycle)
        for value in (float("nan"), {1: "a"}, (1, 2), {"x": object()},
                      {"x": [float("inf")]}, cycle, "\ud800"):
            with self.subTest(value=type(value)), self.assertRaises(ValidationError):
                canonical_sha256(value)


if __name__ == "__main__":
    unittest.main()
