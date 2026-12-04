"""Small, framework-independent records for auditable scientific episodes.

These records validate structure and numeric integrity, not scientific truth.
Versions are explicit strings; a manifest must name an immutable input digest.
"""

from __future__ import annotations

from dataclasses import dataclass, fields
import hashlib
import json
import math
import re
from types import MappingProxyType
from typing import Any, Mapping


class ValidationError(ValueError):
    """A record violates the shared data contract."""


def _text(value: object, name: str) -> None:
    if not isinstance(value, str) or not value.strip():
        raise ValidationError(f"{name} must be a nonempty string")


def _number(value: object, name: str) -> float:
    # bool is an int subclass, but is never a valid metric or reward.
    if type(value) not in (int, float):
        raise ValidationError(f"{name} must be a finite number")
    try:
        number = float(value)
    except (OverflowError, ValueError) as exc:
        raise ValidationError(f"{name} must be a finite number") from exc
    if not math.isfinite(number):
        raise ValidationError(f"{name} must be a finite number")
    return number


def _record_fields(value: object, cls: type) -> dict[str, Any]:
    if not isinstance(value, dict) or any(not isinstance(k, str) for k in value):
        raise ValidationError(f"{cls.__name__} must be a JSON object")
    expected = {field.name for field in fields(cls)}
    missing, unknown = expected - value.keys(), value.keys() - expected
    if missing or unknown:
        raise ValidationError(
            f"{cls.__name__}: missing fields {sorted(missing)}; "
            f"unknown fields {sorted(unknown)}"
        )
    return value


def _json_value(value: object) -> None:
    if value is None or type(value) in (str, bool, int):
        return
    if type(value) is float and math.isfinite(value):
        return
    if type(value) is list:
        for item in value:
            _json_value(item)
        return
    if type(value) is dict and all(type(key) is str for key in value):
        for item in value.values():
            _json_value(item)
        return
    raise ValidationError("Expected JSON values with string keys and finite numbers")


def canonical_sha256(value: object) -> str:
    """Hash strict JSON using sorted keys and compact UTF-8 serialization.

This is the package's version-1 encoding, not an RFC 8785 implementation.
It intentionally preserves JSON numeric representations (1 and 1.0 differ).
"""
    try:
        _json_value(value)
        encoded = json.dumps(
            value, sort_keys=True, separators=(",", ":"),
            ensure_ascii=False, allow_nan=False,
        ).encode("utf-8")
    except (TypeError, ValueError, UnicodeError, RecursionError) as exc:
        raise ValidationError(f"Cannot hash invalid JSON: {exc}") from exc
    return hashlib.sha256(encoded).hexdigest()


@dataclass(frozen=True, slots=True)
class TaskManifest:
    """Identity and partition metadata for one task instance.

    ``source_group_id`` is globally namespaced, for example
    ``dataset-name:v2:study-17``. Related instances across environments must
    retain the same group ID to make cross-environment leakage detectable.
    """

    schema_version: int
    environment_id: str
    task_id: str
    task_version: str
    instance_id: str
    family_id: str
    source_group_id: str
    split: str
    input_sha256: str
    verifier_id: str
    verifier_version: str
    evidence_type: str
    dataset_license: str

    def __post_init__(self) -> None:
        if type(self.schema_version) is not int or self.schema_version != 1:
            raise ValidationError("schema_version must be integer 1")
        for field in fields(self):
            if field.name != "schema_version":
                _text(getattr(self, field.name), field.name)
        if self.split not in {"train", "dev", "test", "audit"}:
            raise ValidationError("split must be train, dev, test, or audit")
        if not re.fullmatch(r"[0-9a-f]{64}", self.input_sha256):
            raise ValidationError("input_sha256 must be 64 lowercase hexadecimal characters")
        if self.evidence_type not in {
            "synthetic", "computational_evaluation", "experimental",
        }:
            raise ValidationError("Unsupported evidence_type")

    @classmethod
    def from_dict(cls, value: object) -> TaskManifest:
        return cls(**_record_fields(value, cls))

    def to_dict(self) -> dict[str, Any]:
        return {field.name: getattr(self, field.name) for field in fields(self)}


@dataclass(frozen=True, slots=True)
class VerificationResult:
    """A trusted verifier's result, distinct from an infrastructure failure.

    ``success`` is the verifier's explicit acceptance decision; it need not
    equal ``reward == 1``. A reward can be shaped, while acceptance remains
    defined by the task contract. ``error`` must never become a training zero.
    """

    status: str
    reward: float | None
    success: bool
    metrics: Mapping[str, float]
    reason_codes: tuple[str, ...]

    def __post_init__(self) -> None:
        if not isinstance(self.status, str) or self.status not in {
            "completed", "invalid_submission", "error",
        }:
            raise ValidationError("Unsupported verification status")
        if type(self.success) is not bool:
            raise ValidationError("success must be a boolean")
        if self.status == "error":
            if self.reward is not None or self.success:
                raise ValidationError("error requires reward=None and success=False")
        else:
            reward = _number(self.reward, "reward")
            if not 0 <= reward <= 1:
                raise ValidationError("reward must be in [0, 1]")
            object.__setattr__(self, "reward", reward)
            if self.status == "invalid_submission" and (reward != 0 or self.success):
                raise ValidationError("invalid_submission requires reward=0 and success=False")
        if not isinstance(self.metrics, Mapping):
            raise ValidationError("metrics must map names to finite numbers")
        copied_metrics = {}
        for name, value in self.metrics.items():
            _text(name, "metric name")
            copied_metrics[name] = _number(value, f"metrics.{name}")
        object.__setattr__(self, "metrics", MappingProxyType(copied_metrics))
        if not isinstance(self.reason_codes, (list, tuple)):
            raise ValidationError("reason_codes must be an array of strings")
        for reason in self.reason_codes:
            _text(reason, "reason code")
        object.__setattr__(self, "reason_codes", tuple(self.reason_codes))

    @classmethod
    def from_dict(cls, value: object) -> VerificationResult:
        return cls(**_record_fields(value, cls))

    def to_dict(self) -> dict[str, Any]:
        return {
            "status": self.status,
            "reward": self.reward,
            "success": self.success,
            "metrics": dict(self.metrics),
            "reason_codes": list(self.reason_codes),
        }
