"""Public deterministic calibration fixture for infrastructure validation.

This tiny synthetic ordinary-least-squares task demonstrates a reset/step
contract. Its generator and verifier are public. It is not a hidden benchmark,
a demonstration of scientific generalization, or an execution sandbox.
"""

from __future__ import annotations

import copy
import hashlib
import math
import sys

from .contracts import TaskManifest, ValidationError, VerificationResult, canonical_sha256


VERSION = "1.0.0"
TOLERANCE = 1e-6
_INSTRUCTION = (
    "Fit y = slope * x + intercept to the seven observations using ordinary "
    "least squares with an intercept. Return exactly a JSON object with numeric "
    "slope and intercept. Each coefficient must be within absolute tolerance "
    "1e-6 of the least-squares estimate."
)


def _finite(value: object) -> float:
    if type(value) not in (int, float):
        raise ValidationError("Expected a finite JSON number, not a boolean")
    try:
        result = float(value)
    except (ValueError, OverflowError) as exc:
        raise ValidationError("Expected a finite JSON number") from exc
    if not math.isfinite(result):
        raise ValidationError("Expected a finite JSON number")
    return result


def _draw(seed: int, label: str, bound: int) -> int:
    raw = hashlib.sha256(f"science-envs/calibration-v1/{seed}/{label}".encode()).digest()
    return int.from_bytes(raw[:8], "big") % (2 * bound + 1) - bound


def make_task(seed: int, split: str = "train") -> tuple[TaskManifest, dict]:
    """Create a bounded synthetic instance, with identical input across splits.

    Source grouping is seed-based only for this public fixture. Scientific
    datasets require domain-specific grouping; changing a seed is no evidence
    of independence from another task family or scientific study.
    """
    if type(seed) is not int or not 0 <= seed < 2 ** 63:
        raise ValidationError("seed must be an integer in [0, 2**63)")
    slope_milli = _draw(seed, "slope", 8000)
    intercept_milli = _draw(seed, "intercept", 10000)
    xs = list(range(-3, 4))
    ys = [
        (slope_milli * x + intercept_milli + _draw(seed, f"noise:{x}", 100)) / 1000
        for x in xs
    ]
    observation = {
        "instruction": _INSTRUCTION,
        "coefficient_tolerance": TOLERANCE,
        "data": {"x": xs, "y": ys},
    }
    manifest = TaskManifest(
        schema_version=1, environment_id="linear-calibration",
        task_id="TASK-CALIBRATION-001", task_version=VERSION,
        instance_id=f"calibration-{seed}", family_id="least-squares-linear-calibration",
        source_group_id=f"science-envs/calibration-v1/seed/{seed}", split=split,
        input_sha256=canonical_sha256(observation),
        verifier_id="ordinary-least-squares", verifier_version=VERSION,
        evidence_type="synthetic", dataset_license="MIT",
    )
    return manifest, observation


def reference_solution(observation: object) -> dict[str, float]:
    """Compute the fixture's least-squares coefficients from validated inputs.

    This is a public reference solver for tests and demonstrations, not an
    oracle made available to an agent during private evaluation.
    """
    if not isinstance(observation, dict) or set(observation) != {
        "instruction", "coefficient_tolerance", "data",
    }:
        raise ValidationError("Malformed reference observation")
    if observation["instruction"] != _INSTRUCTION:
        raise ValidationError("Unexpected fixture instruction")
    if _finite(observation["coefficient_tolerance"]) != TOLERANCE:
        raise ValidationError("Unexpected coefficient tolerance")
    data = observation["data"]
    if not isinstance(data, dict) or set(data) != {"x", "y"}:
        raise ValidationError("Reference data must contain x and y")
    if type(data["x"]) is not list or type(data["y"]) is not list:
        raise ValidationError("Reference x and y must be arrays")
    if len(data["x"]) != 7 or len(data["y"]) != 7:
        raise ValidationError("The calibration fixture requires seven observations")
    xs, ys = [_finite(x) for x in data["x"]], [_finite(y) for y in data["y"]]
    if xs != list(range(-3, 4)):
        raise ValidationError("Unexpected fixture x coordinates")
    try:
        x_mean = math.fsum(xs) / len(xs)
        y_mean = math.fsum(ys) / len(ys)
        numerator = math.fsum((x - x_mean) * (y - y_mean) for x, y in zip(xs, ys))
        denominator = math.fsum((x - x_mean) ** 2 for x in xs)
        slope = _finite(numerator / denominator)
        intercept = _finite(y_mean - slope * x_mean)
    except (OverflowError, ValueError, ZeroDivisionError) as exc:
        raise ValidationError("Reference coefficients are not numerically representable") from exc
    return {"slope": slope, "intercept": intercept}


def verify(observation: object, submission: object) -> VerificationResult:
    """Grade an answer; distinguish broken reference data from an invalid answer."""
    try:
        expected = reference_solution(observation)
    except ValidationError:
        return VerificationResult("error", None, False, {}, ("invalid_reference",))
    if not isinstance(submission, dict) or set(submission) != {"slope", "intercept"}:
        return VerificationResult("invalid_submission", 0, False, {}, ("invalid_answer_schema",))
    try:
        actual = {name: _finite(submission[name]) for name in expected}
    except ValidationError:
        return VerificationResult("invalid_submission", 0, False, {}, ("non_finite_coefficient",))
    errors = {f"{name}_abs_error": abs(actual[name] - expected[name]) for name in expected}
    success = all(error <= TOLERANCE for error in errors.values())
    # A finite answer can still overflow when subtracted from an extreme
    # reference. Retain finite diagnostics and explicitly report saturation.
    overflow = any(not math.isfinite(error) for error in errors.values())
    metrics = {name: min(error, sys.float_info.max) for name, error in errors.items()}
    reasons = () if success else ("coefficient_mismatch",)
    if overflow:
        reasons += ("error_metric_saturated",)
    return VerificationResult("completed", float(success), success, metrics, reasons)


class CalibrationEnv:
    """One submission per reset; observations are copied away from verifier state."""

    def __init__(self) -> None:
        self._manifest: TaskManifest | None = None
        self._observation: dict | None = None
        self._terminal = False

    @property
    def manifest(self) -> TaskManifest:
        if self._manifest is None:
            raise RuntimeError("Call reset before requesting the manifest")
        return self._manifest

    def reset(self, seed: int = 0, split: str = "train") -> dict:
        manifest, observation = make_task(seed, split)
        self._manifest = manifest
        self._observation = observation
        self._terminal = False
        return copy.deepcopy(observation)

    def step(self, submission: object) -> VerificationResult:
        if self._observation is None:
            raise RuntimeError("Call reset before step")
        if self._terminal:
            raise RuntimeError("Episode is terminal; call reset before another step")
        self._terminal = True
        return verify(self._observation, submission)
