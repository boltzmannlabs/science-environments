import copy
import unittest

from science_envs.calibration import make_task, reference_solution
from science_envs.contracts import TaskManifest, ValidationError, canonical_sha256
from science_envs.episodes import export_sft, record_episode, validate_episode


def episode(seed=7, split="train", submission=None):
    manifest, observation = make_task(seed, split)
    if submission is None:
        submission = reference_solution(observation)
    return manifest, record_episode(seed, split, submission,
                                    policy_id="analytic-ols-v1", policy_kind="reference")


def rehash(record):
    record["record_sha256"] = canonical_sha256(
        {key: value for key, value in record.items() if key != "record_sha256"})


class EpisodeTests(unittest.TestCase):
    def test_record_replay_and_sft_preserve_evidence(self):
        manifest, record = episode()
        parsed, result = validate_episode(record)
        self.assertEqual(parsed, manifest)
        self.assertTrue(result.success)
        rows = export_sft([record], [manifest])
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["metadata"]["policy"]["kind"], "reference")
        self.assertEqual(rows[0]["messages"][1]["role"], "assistant")
        self.assertNotIn("verification", rows[0]["messages"][0]["content"])

    def test_failed_submission_cannot_be_exported(self):
        manifest, record = episode(submission={"slope": 12345, "intercept": 12345})
        self.assertFalse(record["verification"]["success"])
        with self.assertRaises(ValidationError):
            export_sft([record], [manifest])

    def test_forged_success_rejected_even_after_hash_recomputed(self):
        manifest, record = episode(submission={"slope": 12345, "intercept": 12345})
        record["verification"].update(success=True, reward=1.0)
        rehash(record)
        with self.assertRaisesRegex(ValidationError, "independent replay"):
            export_sft([record], [manifest])

    def test_holdouts_and_relabelled_holdouts_rejected(self):
        for split in ("dev", "test", "audit"):
            with self.subTest(split=split):
                manifest, record = episode(split=split)
                with self.assertRaises(ValidationError):
                    export_sft([record], [manifest])
                record["manifest"]["split"] = "train"
                rehash(record)
                with self.assertRaisesRegex(ValidationError, "trusted catalog"):
                    export_sft([record], [manifest])

    def test_catalog_overlap_rejected_before_export(self):
        manifest, record = episode()
        duplicate = manifest.to_dict()
        duplicate.update(instance_id="other-instance", split="test")
        with self.assertRaisesRegex(ValidationError, "overlapping splits"):
            export_sft([record], [manifest, TaskManifest.from_dict(duplicate)])

    def test_source_and_verifier_changes_rejected(self):
        manifest, original = episode()
        for change in ("implementation", "verifier", "observation"):
            record = copy.deepcopy(original)
            if change == "implementation":
                record["implementation_sha256"] = "0" * 64
            elif change == "verifier":
                record["manifest"]["verifier_version"] = "2.0.0"
            else:
                record["observation"]["data"]["y"][0] += 1
            rehash(record)
            with self.subTest(change=change), self.assertRaises(ValidationError):
                export_sft([record], [manifest])

    def test_empty_unregistered_or_duplicate_exports_fail(self):
        manifest, record = episode()
        other, _ = episode(seed=8)
        for records, catalog in (([], [manifest]), ([record], []), ([record], [other]),
                                 ([record, record], [manifest])):
            with self.subTest(records=len(records), catalog=len(catalog)):
                with self.assertRaises(ValidationError):
                    export_sft(records, catalog)

    def test_content_hash_and_metadata_checks(self):
        manifest, original = episode()
        for field, value in (("run_id", "other"), ("created_at", "yesterday"),
                             ("schema_version", True), ("policy", {}),
                             ("record_sha256", "0" * 64)):
            record = copy.deepcopy(original)
            record[field] = value
            with self.subTest(field=field), self.assertRaises(ValidationError):
                export_sft([record], [manifest])

    def test_export_does_not_mutate_original_record(self):
        manifest, record = episode()
        original = copy.deepcopy(record)
        rows = export_sft([record], [manifest])
        rows[0]["metadata"]["policy"]["id"] = "changed"
        self.assertEqual(record, original)


if __name__ == "__main__":
    unittest.main()
