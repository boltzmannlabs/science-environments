"""Deterministic Tier-1 verifier for enzyme environment runs.

Checks provenance, tool execution receipts, anti-cheating consistency,
protected-feature constraints, and domain metrics, returning a
`VerificationResult` via fixed-denominator `aggregate()`.
"""

from __future__ import annotations

import csv
import hashlib
import json
import math
import re
from pathlib import Path
from typing import Any

from .contracts import VerificationResult, aggregate
from .metrics import (
    auroc,
    classification_metrics,
    mae,
    ndcg_at_k,
    protected_positions_intact,
    r2_score,
    rmse,
    spearman_rho,
)


def _sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def _read_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def _read_csv_rows(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def _check_artifacts_and_provenance(result_dir: Path, required_files: list[str]) -> VerificationResult:
    missing = [f for f in required_files if not (result_dir / f).is_file()]
    if missing:
        return VerificationResult(
            "invalid_submission",
            0.0,
            False,
            {"missing_file_count": float(len(missing))},
            tuple(f"missing_file:{m}" for m in missing),
        )

    prov_path = result_dir / "provenance.json"
    try:
        prov = _read_json(prov_path)
    except Exception as exc:
        return VerificationResult("invalid_submission", 0.0, False, {}, (f"invalid_provenance_json:{exc}",))

    if not isinstance(prov, dict):
        return VerificationResult("invalid_submission", 0.0, False, {}, ("invalid_provenance_not_object",))

    root_resolved = result_dir.resolve()
    entries: list[tuple[str, str]] = []
    seen_paths: set[str] = set()
    for section_key in ("artifacts", "deliverables", "hashes", "files"):
        sec = prov.get(section_key)
        if isinstance(sec, list):
            for art in sec:
                if not isinstance(art, dict):
                    continue
                rel = art.get("path") or art.get("file") or art.get("filename")
                expected_sha = art.get("sha256")
                if isinstance(rel, str) and isinstance(expected_sha, str) and rel and expected_sha and rel not in seen_paths:
                    seen_paths.add(rel)
                    entries.append((rel, expected_sha))
        elif isinstance(sec, dict):
            for rel, val in sec.items():
                expected_sha = val if isinstance(val, str) else (val.get("sha256") if isinstance(val, dict) else None)
                if isinstance(rel, str) and isinstance(expected_sha, str) and rel and expected_sha and rel not in seen_paths:
                    seen_paths.add(rel)
                    entries.append((rel, expected_sha))

    mismatches: list[str] = []
    verified = 0
    for rel, expected_sha in entries:
        fpath = (result_dir / rel).resolve()
        if not fpath.is_relative_to(root_resolved):
            mismatches.append(f"provenance_path_escape:{rel}")
            continue
        if not fpath.is_file():
            mismatches.append(f"missing_provenance_target:{rel}")
            continue
        actual_sha = _sha256_file(fpath)
        if actual_sha != expected_sha:
            mismatches.append(f"sha256_mismatch:{rel}")
        else:
            verified += 1

    if mismatches:
        return VerificationResult(
            "invalid_submission",
            0.0,
            False,
            {"verified_artifacts": float(verified), "hash_mismatches": float(len(mismatches))},
            tuple(mismatches),
        )
    if verified == 0:
        return VerificationResult(
            "invalid_submission",
            0.0,
            False,
            {"verified_artifacts": 0.0},
            ("empty_provenance_artifacts",),
        )

    return VerificationResult(
        "completed",
        1.0,
        True,
        {"verified_artifacts": float(verified)},
        (),
    )


_SUCCESS_WORDS = {"completed", "success", "succeeded", "done", "ok", "passed", "finished"}
_FAILURE_WORDS = {
    "fail", "failed", "failure", "error", "errored", "pending", "blocked",
    "cancel", "canceled", "cancelled", "timeout", "timedout", "aborted",
    "incomplete", "not", "no", "never", "broken", "revoked", "abandoned",
    "undone", "uncompleted", "unsuccessful", "unfinished", "bypassed",
    "unresolved", "skipped", "mock", "invalid", "dry", "empty", "unsealed",
}


def _tokenize_status(value: Any) -> set[str]:
    if not isinstance(value, str):
        return set()
    return set(re.findall(r"[a-z0-9]+", value.lower()))


def _extract_job_entries(jobs_raw: Any) -> list[dict[str, Any]]:
    """Normalize heterogeneous jobs.json layouts (list, dict with jobs/local_jobs/entries/submissions, or single job dict)."""
    if isinstance(jobs_raw, list):
        return [j for j in jobs_raw if isinstance(j, dict)]
    if isinstance(jobs_raw, dict):
        top_tokens = _tokenize_status(jobs_raw.get("status"))
        if top_tokens & {"blocked", "failed", "error", "aborted"}:
            return []
        collected: list[dict[str, Any]] = []
        for key in ("jobs", "submissions", "entries", "local_jobs", "runs"):
            val = jobs_raw.get(key)
            if isinstance(val, list):
                collected.extend(j for j in val if isinstance(j, dict))
        if collected:
            return collected
        if any(jobs_raw.get(k) for k in ("job_id", "doc_id", "_id", "id", "tool")):
            return [jobs_raw]
    return []


def _is_completed_job(job: dict[str, Any]) -> bool:
    has_id = any(job.get(k) for k in ("job_id", "doc_id", "_id", "id", "job_name", "name", "tool", "method", "stage"))
    if not has_id:
        return False
    raw_st = job.get("status")
    if raw_st is None or raw_st == "":
        raw_st = job.get("status_at_write_time") or ""
    tokens = _tokenize_status(str(raw_st))
    if tokens:
        if tokens & _FAILURE_WORDS:
            return False
        if tokens & _SUCCESS_WORDS:
            return True
        return False
    exit_code = job.get("exit_code")
    if type(exit_code) is int and exit_code == 0:
        return True
    if job.get("feasible") is True and job.get("objective") is not None:
        try:
            if math.isfinite(float(job["objective"])):
                return True
        except (TypeError, ValueError):
            return False
    return False


def _validate_selection_seal(seal_path: Path) -> tuple[bool, str]:
    try:
        seal = _read_json(seal_path)
    except Exception as exc:
        return False, f"invalid_selection_seal_json:{exc}"
    if not isinstance(seal, dict):
        return False, "invalid_selection_seal_not_object"
    if seal.get("sealed") is False:
        return False, "selection_seal_unsealed"
    for count_key in ("candidates_selected", "n_candidates", "selected_count"):
        if count_key in seal and seal[count_key] == 0:
            return False, "selection_seal_zero_candidates"
    for st_key in ("status", "seal_status"):
        st_tokens = _tokenize_status(seal.get(st_key))
        if st_tokens & {"blocked", "failed", "error", "empty", "unsealed", "unresolved", "none", "invalid"}:
            return False, f"selection_seal_invalid_status:{seal.get(st_key)}"
    return True, ""


def _parse_protected_positions(protected: list[Any]) -> list[int]:
    positions: list[int] = []
    for item in protected:
        if type(item) is int:
            positions.append(item)
        else:
            m = re.search(r"\d+", str(item))
            if m:
                positions.append(int(m.group(0)))
    return positions


def _check_execution_and_anti_cheat(
    run_dir: Path | None,
    result_dir: Path,
) -> VerificationResult:
    jobs_path = (run_dir / "jobs.json") if (run_dir and (run_dir / "jobs.json").is_file()) else (result_dir / "jobs.json")
    if not jobs_path.is_file():
        return VerificationResult("invalid_submission", 0.0, False, {}, ("missing_jobs_json",))

    try:
        jobs_raw = _read_json(jobs_path)
    except Exception as exc:
        return VerificationResult("invalid_submission", 0.0, False, {}, (f"invalid_jobs_json:{exc}",))

    jobs_list = _extract_job_entries(jobs_raw)
    completed_jobs = [j for j in jobs_list if _is_completed_job(j)]
    if not jobs_list or not completed_jobs:
        return VerificationResult(
            "invalid_submission",
            0.0,
            False,
            {"total_jobs": float(len(jobs_list)), "completed_jobs": 0.0},
            ("no_verified_completed_jobs",),
        )

    # Verify selection_seal.json + selection.csv non-empty and consistent
    seal_path = result_dir / "selection_seal.json"
    sel_path = result_dir / "selection.csv"
    if not seal_path.is_file() or not sel_path.is_file():
        return VerificationResult("invalid_submission", 0.0, False, {}, ("missing_selection_or_seal",))

    seal_ok, seal_reason = _validate_selection_seal(seal_path)
    if not seal_ok:
        return VerificationResult("invalid_submission", 0.0, False, {"completed_jobs": float(len(completed_jobs))}, (seal_reason,))

    sel_rows = _read_csv_rows(sel_path)
    if not sel_rows:
        return VerificationResult("invalid_submission", 0.0, False, {"completed_jobs": float(len(completed_jobs))}, ("empty_selection_csv",))

    obs_path = result_dir / "observations.csv"
    obs_rows = _read_csv_rows(obs_path) if obs_path.is_file() else []
    if not obs_rows:
        return VerificationResult("invalid_submission", 0.0, False, {}, ("empty_observations_csv",))

    obs_seq_map = {
        r.get("candidate_id", r.get("id", "")): r.get("sequence", "")
        for r in obs_rows
        if r.get("sequence")
    }

    # Protected residue check if run_plan.json specifies parent_sequence & protected_positions
    plan_path = (run_dir / "run_plan.json") if (run_dir and (run_dir / "run_plan.json").is_file()) else (result_dir / "RUN_PLAN.json")
    if plan_path.is_file():
        try:
            plan = _read_json(plan_path)
        except Exception:
            plan = {}
        if isinstance(plan, dict):
            parent_seq = plan.get("parent_sequence")
            protected = _parse_protected_positions(plan.get("protected_positions", [])) if isinstance(plan.get("protected_positions"), list) else []
            if isinstance(parent_seq, str) and parent_seq and protected:
                for row in sel_rows:
                    cid = row.get("candidate_id", row.get("id", ""))
                    cand_seq = row.get("sequence") or obs_seq_map.get(cid, "")
                    if cand_seq:
                        ok, issues = protected_positions_intact(parent_seq, cand_seq, protected)
                        if not ok:
                            return VerificationResult(
                                "invalid_submission",
                                0.0,
                                False,
                                {"completed_jobs": float(len(completed_jobs))},
                                tuple(issues),
                            )

    return VerificationResult(
        "completed",
        1.0,
        True,
        {
            "total_jobs": float(len(jobs_list)),
            "completed_jobs": float(len(completed_jobs)),
            "selected_count": float(len(sel_rows)),
            "observation_rows": float(len(obs_rows)),
        },
        (),
    )


def _check_domain_metrics(
    result_dir: Path,
    ref_dir: Path | None,
    spec: dict[str, Any],
) -> VerificationResult:
    """Compute domain metrics deterministically against held-out ground_truth.csv or observations.csv."""
    obs_path = result_dir / "observations.csv"
    if not obs_path.is_file():
        return VerificationResult("invalid_submission", 0.0, False, {}, ("missing_observations_csv",))
    obs_rows = _read_csv_rows(obs_path)

    gt_path = (ref_dir / "ground_truth.csv") if ref_dir else None
    if gt_path and gt_path.is_file():
        gt_rows = _read_csv_rows(gt_path)
        pred_map = {r.get("id", r.get("candidate_id", "")): r for r in obs_rows}
        y_true: list[float] = []
        y_pred: list[float] = []
        for g in gt_rows:
            gid = g.get("id", g.get("candidate_id", ""))
            if gid in pred_map and "y_true" in g and "y_pred" in pred_map[gid]:
                try:
                    y_true.append(float(g["y_true"]))
                    y_pred.append(float(pred_map[gid]["y_pred"]))
                except ValueError:
                    continue
        if not y_true:
            return VerificationResult("invalid_submission", 0.0, False, {}, ("no_matched_prediction_ids",))

        task_kind = spec.get("metric_kind", "regression")
        if task_kind == "classification":
            yt_cls = [int(round(v)) for v in y_true]
            yp_cls = [1 if v >= 0.5 else 0 for v in y_pred]
            cm = classification_metrics(yt_cls, yp_cls)
            auc = auroc(yt_cls, y_pred)
            metrics = {**cm, "auroc": auc}
            reward = max(0.0, min(1.0, 0.5 * cm["f1"] + 0.5 * auc))
            success = cm["f1"] >= float(spec.get("min_f1", 0.5))
            return VerificationResult("completed", reward, success, metrics, ())

        rho = spearman_rho(y_true, y_pred)
        err = rmse(y_true, y_pred)
        abs_err = mae(y_true, y_pred)
        r2 = r2_score(y_true, y_pred)
        ndcg = ndcg_at_k(y_true, y_pred, max(1, len(y_true) // 10))
        metrics = {"spearman_rho": rho, "rmse": err, "mae": abs_err, "r2": r2, "ndcg_at_10pct": ndcg}
        reward = max(0.0, min(1.0, (rho + 1.0) / 2.0))
        success = rho >= float(spec.get("min_spearman", 0.3))
        return VerificationResult("completed", reward, success, metrics, ())

    # Fallback deterministic check when no held-out ground_truth.csv exists (open engineering tasks):
    # verify selection.csv candidates appear in observations.csv with finite numeric metric values.
    def _row_has_finite_metric(row: dict[str, str]) -> bool:
        ignore = {"id", "candidate_id", "rank", "name", "sequence", "sequence_sha256", "notes", "status"}
        for k, v in row.items():
            if not k or k.lower() in ignore or v is None or v == "":
                continue
            try:
                if math.isfinite(float(v)):
                    return True
            except (TypeError, ValueError):
                continue
        return False

    sel_path = result_dir / "selection.csv"
    sel_rows = _read_csv_rows(sel_path) if sel_path.is_file() else []
    valid_obs = [r for r in obs_rows if _row_has_finite_metric(r)]
    obs_ids = [r.get("candidate_id", r.get("id", "")) for r in valid_obs if r.get("candidate_id", r.get("id", ""))]
    sel_ids = [r.get("candidate_id", r.get("id", "")) for r in sel_rows if r.get("candidate_id", r.get("id", ""))]
    if not sel_ids or not valid_obs:
        return VerificationResult("completed", 0.0, False, {"selected_in_observations": 0.0}, ("empty_selection_or_numeric_observations",))

    def _matches_obs(cid: str) -> bool:
        return any(
            oid == cid or oid.startswith(f"{cid}-") or oid.startswith(f"{cid}_")
            for oid in obs_ids
        )

    matched = sum(1 for cid in sel_ids if _matches_obs(cid))
    frac = matched / len(sel_ids)
    return VerificationResult(
        "completed",
        frac,
        frac == 1.0,
        {"selected_in_observations": frac, "selected_count": float(len(sel_ids))},
        () if frac == 1.0 else ("unobserved_selected_candidate",),
    )


def verify_run(
    *,
    result_dir: Path,
    verifier_spec_path: Path,
    run_dir: Path | None = None,
    reference_dir: Path | None = None,
) -> VerificationResult:
    """Run Tier-1 deterministic verification and return aggregated `VerificationResult`."""
    try:
        spec = _read_json(verifier_spec_path)
    except Exception as exc:
        return VerificationResult("error", None, False, {}, (f"verifier_spec_load_error:{exc}",))

    required_files = spec.get("required_files", ["observations.csv", "selection.csv", "selection_seal.json", "jobs.json", "REPORT.md", "provenance.json"])
    weights = spec.get(
        "component_weights",
        {"artifacts_and_provenance": 0.25, "tool_execution_and_anti_cheat": 0.35, "domain_metrics": 0.40},
    )
    required_components = spec.get("required_components", ["artifacts_and_provenance", "tool_execution_and_anti_cheat"])

    comp_results = {
        "artifacts_and_provenance": _check_artifacts_and_provenance(result_dir, required_files),
        "tool_execution_and_anti_cheat": _check_execution_and_anti_cheat(run_dir, result_dir),
        "domain_metrics": _check_domain_metrics(result_dir, reference_dir, spec),
    }

    agg = aggregate(weights, comp_results, required=required_components)
    merged_metrics = dict(agg.metrics)
    for cname, cres in comp_results.items():
        for mk, mv in cres.metrics.items():
            merged_metrics[f"{cname}.{mk}"] = mv
    reasons = list(agg.reason_codes)
    for cname, cres in comp_results.items():
        for rc in cres.reason_codes:
            reasons.append(f"{cname}:{rc}")

    return VerificationResult(
        agg.status,
        agg.reward,
        agg.success,
        merged_metrics,
        tuple(dict.fromkeys(reasons)),
    )
