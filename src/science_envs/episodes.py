"""Auditable records and reverified SFT export for the public calibration fixture.

Hashes detect changed content; they are not signatures or proof of authorship.
The catalog and exporter must be controlled by the training operator, not the
candidate. This module does not implement an on-policy RL replay buffer.
"""

from __future__ import annotations

import copy
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import uuid

from .calibration import make_task, verify
from .contracts import TaskManifest, ValidationError, VerificationResult, canonical_sha256
from .partitions import audit_partitions


def implementation_sha256() -> str:
    files = ("contracts.py", "calibration.py", "episodes.py", "partitions.py")
    return canonical_sha256({name: hashlib.sha256(Path(__file__).with_name(name).read_bytes()).hexdigest()
                             for name in files})


def record_episode(seed: int, split: str, submission: dict, *, policy_id: str,
                   policy_kind: str) -> dict:
    if not isinstance(policy_id, str) or not policy_id.strip():
        raise ValidationError("policy_id must identify the actual producer")
    if policy_kind not in ("reference", "external_submission"):
        raise ValidationError("unsupported policy_kind")
    canonical_sha256(submission)  # Reject non-JSON or non-finite data before recording.
    manifest, observation = make_task(seed, split)
    result = verify(observation, submission)
    now = datetime.now(timezone.utc)
    record = {
        "schema_version": 1,
        "record_type": "public_calibration_fixture",
        "run_id": f"RUN-{now.strftime('%Y%m%dT%H%M%SZ')}-{uuid.uuid4().hex[:12]}",
        "created_at": now.isoformat(),
        "seed": seed,
        "implementation_sha256": implementation_sha256(),
        "manifest": manifest.to_dict(),
        "observation": observation,
        "submission": copy.deepcopy(submission),
        "policy": {"id": policy_id, "kind": policy_kind},
        "verification": result.to_dict(),
    }
    record["record_sha256"] = canonical_sha256(record)
    return record


def validate_episode(record: object) -> tuple[TaskManifest, VerificationResult]:
    keys = {"schema_version", "record_type", "run_id", "created_at", "seed",
            "implementation_sha256", "manifest", "observation", "submission",
            "policy", "verification", "record_sha256"}
    if not isinstance(record, dict) or set(record) != keys:
        raise ValidationError("episode has missing or unknown fields")
    if type(record["schema_version"]) is not int or record["schema_version"] != 1:
        raise ValidationError("unsupported episode schema_version")
    if record["record_type"] != "public_calibration_fixture":
        raise ValidationError("only public calibration fixture records are supported")
    if not isinstance(record["run_id"], str) or not record["run_id"].startswith("RUN-"):
        raise ValidationError("invalid run_id")
    try:
        created = datetime.fromisoformat(record["created_at"])
        if created.utcoffset() is None:
            raise ValueError("missing timezone")
    except (TypeError, ValueError) as exc:
        raise ValidationError("created_at must be an ISO timestamp with timezone") from exc
    policy = record["policy"]
    if (not isinstance(policy, dict) or set(policy) != {"id", "kind"}
            or not isinstance(policy["id"], str) or not policy["id"].strip()
            or policy["kind"] not in ("reference", "external_submission")):
        raise ValidationError("invalid policy identity")
    payload = {key: value for key, value in record.items() if key != "record_sha256"}
    if canonical_sha256(payload) != record["record_sha256"]:
        raise ValidationError("episode content hash mismatch")
    if record["implementation_sha256"] != implementation_sha256():
        raise ValidationError("implementation changed; replay with the recorded source revision")
    manifest = TaskManifest.from_dict(record["manifest"])
    expected_manifest, observation = make_task(record["seed"], manifest.split)
    if expected_manifest.to_dict() != manifest.to_dict():
        raise ValidationError("task or verifier identity does not match this fixture")
    if canonical_sha256(record["observation"]) != canonical_sha256(observation):
        raise ValidationError("observation does not match the generated task")
    recorded = VerificationResult.from_dict(record["verification"])
    replayed = verify(observation, record["submission"])
    if recorded.to_dict() != replayed.to_dict():
        raise ValidationError("recorded verification differs from independent replay")
    return manifest, replayed


def export_sft(records: list[dict], catalog: list[TaskManifest]) -> list[dict]:
    """Export successful training records against a trusted full split catalog.

    The caller must include all dataset partitions in `catalog`. These checks
    cannot detect deliberately omitted holdouts or incorrectly assigned groups.
    """
    if not records or not catalog:
        raise ValidationError("records and the trusted split catalog must be nonempty")
    if audit_partitions(catalog):
        raise ValidationError("catalog contains duplicate identities or overlapping splits")
    declared = {(m.environment_id, m.instance_id): m for m in catalog}
    exported, seen_runs = [], set()
    for record in records:
        manifest, result = validate_episode(record)
        declared_manifest = declared.get((manifest.environment_id, manifest.instance_id))
        if declared_manifest is None or declared_manifest.to_dict() != manifest.to_dict():
            raise ValidationError("episode manifest does not match the trusted catalog")
        if manifest.split != "train":
            raise ValidationError("only the train partition may be exported")
        if result.status != "completed" or not result.success:
            raise ValidationError("only successfully reverified episodes may be exported")
        if record["run_id"] in seen_runs:
            raise ValidationError("duplicate run_id in export")
        seen_runs.add(record["run_id"])
        exported.append({
            "messages": [
                {"role": "user", "content": json.dumps(record["observation"], sort_keys=True)},
                {"role": "assistant", "content": json.dumps(record["submission"], sort_keys=True)},
            ],
            "metadata": {
                "run_id": record["run_id"],
                "record_sha256": record["record_sha256"],
                "manifest": manifest.to_dict(),
                "policy": copy.deepcopy(record["policy"]),
                "evidence_type": "synthetic",
                "training_format": "sft_messages",
            },
        })
    return exported
