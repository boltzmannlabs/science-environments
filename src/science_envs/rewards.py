"""Fixed-denominator reward aggregation with explicit acceptance gates."""

from __future__ import annotations

from collections.abc import Mapping, Sequence
import math

from .contracts import ValidationError, VerificationResult


def aggregate(
    weights: Mapping[str, float],
    results: Mapping[str, VerificationResult],
    *,
    required: Sequence[str] = (),
) -> VerificationResult:
    """Aggregate trusted verifier outputs without rewarding omitted artifacts.

    Each positive weight belongs to a predeclared component. A missing result
    represents an omitted agent artifact and contributes zero with its weight
    retained. Evaluator failures must instead be submitted as ``error``;
    any such error invalidates the episode and yields no training reward.

    Required components must succeed before any positive reward is returned.
    Overall success requires every declared component to succeed. Coverage is
    diagnostic only and never causes renormalization over observed components.
    Invalid configuration raises ValidationError; it is not an agent failure.
    """
    if not isinstance(weights, Mapping) or not weights:
        raise ValidationError("weights must be a nonempty mapping")
    checked_weights = {}
    for name, weight in weights.items():
        if not isinstance(name, str) or not name.strip():
            raise ValidationError("Component names must be nonempty strings")
        if type(weight) not in (int, float):
            raise ValidationError("Component weights must be positive finite numbers")
        try:
            value = float(weight)
        except (ValueError, OverflowError) as exc:
            raise ValidationError("Component weights must be positive finite numbers") from exc
        if not math.isfinite(value) or value <= 0:
            raise ValidationError("Component weights must be positive finite numbers")
        checked_weights[name] = value
    if not isinstance(results, Mapping):
        raise ValidationError("results must map declared names to VerificationResult records")
    if any(name not in checked_weights for name in results):
        raise ValidationError("results contains an undeclared component")
    if any(not isinstance(result, VerificationResult) for result in results.values()):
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
    failed_evaluators = sorted(name for name, result in results.items() if result.status == "error")
    if failed_evaluators:
        return VerificationResult(
            "error", None, False, metrics,
            tuple(f"verifier_error:{name}" for name in failed_evaluators),
        )
    missing = sorted(set(checked_weights) - set(results))
    failed_required = sorted(name for name in required if name not in results or not results[name].success)
    reasons = tuple(f"missing_component:{name}" for name in missing)
    reasons += tuple(f"required_component_failed:{name}" for name in failed_required)
    numerator = math.fsum(scaled[name] * result.reward for name, result in results.items())
    reward = 0.0 if failed_required else min(1.0, max(0.0, numerator / denominator))
    success = not missing and all(result.success for result in results.values())
    return VerificationResult("completed", reward, success, metrics, reasons)
