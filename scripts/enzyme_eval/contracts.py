"""Post-training data contracts and fixed-denominator reward aggregation.

Aligned with the repository's `feat/post-training-foundation` ADR 0001 contract
(`TaskManifest`, `VerificationResult`, `aggregate`) with zero external dependencies.
"""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from dataclasses import dataclass, fields
import hashlib
import json
import math
import re
from types import MappingProxyType
from typing import Any


class ValidationError(ValueError):
    """A record violates the shared data contract."""


def _text(value: object, name: str) -> None:
    if not isinstance(value, str) or not value.strip():
        raise ValidationError(f"{name} must be a nonempty string")


def _number(value: object, name: str) -> float:
    if type(value) not in (int, float):
        raise ValidationError(f"{name} must be a finite number")
    number = float(value)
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
            f"{cls.__name__}: missing fields {sorted(missing)}; unknown fields {sorted(unknown)}"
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
    """Hash strict JSON using sorted keys and compact UTF-8 serialization."""
    try:
        _json_value(value)
        encoded = json.dumps(
            value,
            sort_keys=True,
            separators=(",", ":"),
            ensure_ascii=False,
            allow_nan=False,
        ).encode("utf-8")
    except (TypeError, ValueError, UnicodeError, RecursionError) as exc:
        raise ValidationError(f"Cannot hash invalid JSON: {exc}") from exc
    return hashlib.sha256(encoded).hexdigest()


@dataclass(frozen=True, slots=True)
class TaskManifest:
    """Strict 13-field identity and partition metadata for one task instance."""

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
        if self.evidence_type not in {"synthetic", "computational_evaluation", "experimental"}:
            raise ValidationError("Unsupported evidence_type")

    @classmethod
    def from_dict(cls, value: object) -> TaskManifest:
        return cls(**_record_fields(value, cls))

    def to_dict(self) -> dict[str, Any]:
        return {field.name: getattr(self, field.name) for field in fields(self)}


@dataclass(frozen=True, slots=True)
class VerificationResult:
    """A trusted verifier's result, distinct from an infrastructure failure."""

    status: str
    reward: float | None
    success: bool
    metrics: Mapping[str, float]
    reason_codes: tuple[str, ...]

    def __post_init__(self) -> None:
        if self.status not in {"completed", "invalid_submission", "error"}:
            raise ValidationError("Unsupported VerificationResult status")
        if type(self.success) is not bool:
            raise ValidationError("success must be a boolean")
        if self.status == "error":
            if self.reward is not None or self.success:
                raise ValidationError("Error VerificationResult must have reward=None and success=False")
        else:
            reward = _number(self.reward, "reward")
            if not 0.0 <= reward <= 1.0:
                raise ValidationError("reward must be within [0, 1]")
            object.__setattr__(self, "reward", reward)
        if not isinstance(self.metrics, Mapping):
            raise ValidationError("metrics must be a mapping")
        cleaned: dict[str, float] = {}
        for k, v in self.metrics.items():
            _text(k, "metric key")
            cleaned[k] = _number(v, f"metrics[{k}]")
        object.__setattr__(self, "metrics", MappingProxyType(cleaned))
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


def aggregate(
    weights: Mapping[str, float],
    results: Mapping[str, VerificationResult],
    *,
    required: Sequence[str] = (),
) -> VerificationResult:
    """Fixed-denominator reward aggregation without rewarding omitted artifacts."""
    if not isinstance(weights, Mapping) or not weights:
        raise ValidationError("weights must be a nonempty mapping")
    checked_weights: dict[str, float] = {}
    for name, weight in weights.items():
        _text(name, "component name")
        val = _number(weight, f"weights[{name}]")
        if val <= 0:
            raise ValidationError("Component weights must be positive finite numbers")
        checked_weights[name] = val
    if not isinstance(results, Mapping):
        raise ValidationError("results must map declared names to VerificationResult records")
    if any(name not in checked_weights for name in results):
        raise ValidationError("results contains an undeclared component")
    if any(not isinstance(r, VerificationResult) for r in results.values()):
        raise ValidationError("results must contain validated VerificationResult records")
    if not isinstance(required, Sequence) or isinstance(required, (str, bytes, bytearray)):
        raise ValidationError("required must be a sequence of component names")
    if any(not isinstance(name, str) or name not in checked_weights for name in required):
        raise ValidationError("required contains an undeclared component")
    if len(set(required)) != len(required):
        raise ValidationError("required contains duplicate component names")

    maximum = max(checked_weights.values())
    scaled = {name: weight / maximum for name, weight in checked_weights.items()}
    denominator = math.fsum(scaled.values())
    coverage = len(results) / len(checked_weights)
    weighted_coverage = math.fsum(scaled[name] for name in results) / denominator
    metrics = {"coverage": coverage, "weighted_coverage": weighted_coverage}

    failed_evaluators = sorted(name for name, r in results.items() if r.status == "error")
    if failed_evaluators:
        return VerificationResult(
            "error",
            None,
            False,
            metrics,
            tuple(f"verifier_error:{name}" for name in failed_evaluators),
        )

    missing = sorted(set(checked_weights) - set(results))
    failed_required = sorted(
        name for name in required if name not in results or not results[name].success
    )
    reasons = tuple(f"missing_component:{name}" for name in missing)
    reasons += tuple(f"required_component_failed:{name}" for name in failed_required)
    numerator = math.fsum(scaled[name] * float(r.reward or 0.0) for name, r in results.items())
    reward = 0.0 if failed_required else min(1.0, max(0.0, numerator / denominator))
    success = not missing and all(r.success for r in results.values())
    return VerificationResult("completed", reward, success, metrics, reasons)
