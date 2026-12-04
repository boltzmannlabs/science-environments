import unittest
from dataclasses import replace

from science_envs.contracts import TaskManifest, ValidationError
from science_envs.partitions import audit_partitions


def task(instance="first", split="train", group="dataset:v1:one", digest="a" * 64):
    return TaskManifest(
        schema_version=1, environment_id="measurement", task_id="TASK-001",
        task_version="1", instance_id=instance, family_id="calibration",
        source_group_id=group, split=split, input_sha256=digest,
        verifier_id="verifier", verifier_version="1", evidence_type="synthetic",
        dataset_license="MIT",
    )


class PartitionTests(unittest.TestCase):
    def test_clean_partitions_and_empty_input(self):
        self.assertEqual([], audit_partitions([]))
        self.assertEqual([], audit_partitions([
            task(), task("second", "test", "dataset:v1:two", "b" * 64),
        ]))

    def test_duplicate_identity_even_within_split(self):
        result = audit_partitions([task(), task()])
        self.assertEqual(["duplicate_instance"], [r["code"] for r in result])
        self.assertEqual(["measurement", "first"], result[0]["key"])

    def test_same_input_crossing_splits(self):
        result = audit_partitions([task(), task("second", "audit", "other-group")])
        self.assertEqual(["input_overlap"], [r["code"] for r in result])
        self.assertEqual(["audit", "train"], result[0]["splits"])

    def test_source_group_global_across_environments(self):
        other = replace(task("second", "dev", digest="b" * 64),
                        environment_id="statistics", family_id="other")
        result = audit_partitions([task(), other])
        self.assertEqual(["source_group_overlap"], [r["code"] for r in result])

    def test_related_instances_within_one_split_are_allowed(self):
        self.assertEqual([], audit_partitions([task(), task("second")]))

    def test_order_does_not_change_diagnostics(self):
        records = [task(), task(), task("second", "test")]
        self.assertEqual(audit_partitions(records), audit_partitions(reversed(records)))

    def test_reject_unvalidated_records(self):
        with self.assertRaises(ValidationError):
            audit_partitions([task().to_dict()])


if __name__ == "__main__":
    unittest.main()
