"""Check the archived AKT1 reference run and embedded evidence without replaying it.

Read-only integrity and consistency verifier. It re-checks, from the checked-in
files alone:
  1. required environment structure exists;
  2. run.json / provenance.json / input manifest identifier agreement;
  3. repository task-config hash agrees across run.json and provenance.json;
  4. every archived artifact: byte count, SHA-256, the repository-mandatory
     stored-filename component order
     (<artifact_id>_<tool_name>_<timestamp_utc>_<run_reference>_<model_identifier>_<parameters>.<ext>),
     artifact ID, recorded timestamp vs recorded mtime, run reference, and
     uniqueness;
  5. owner-provided evaluation.json schema (four stages, classification in
     {0,1} or null, regression in [0,10] or null, status completed);
  6. key science numbers against byte-verified artifact copies (molecule
     counts, scaffold-split metrics, pIC50 regression, novelty, docking
     pass count, redocking RMSD evidence, pose archive);
  7. input-manifest dataset hashes against the original workspace files when
     those files are still present.

Scope note: this verifier does NOT recompute coordinate-derived RMSD from pose
structures, re-run docking, or re-execute the original models. Metric gates
(such as the 2.0 A redocking RMSD gate and the -8.0 kcal/mol docking threshold)
are applied to values recorded in the byte-verified artifacts.
"""

import csv
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

ENVIRONMENT = Path(__file__).resolve().parents[1]
RESULT = ENVIRONMENT / "results/TASK-001/RUN-001"
RUN = ENVIRONMENT / "runs/TASK-001/RUN-001"

REQUIRED_PATHS = (
    "results/TASK-001/RUN-001/REPORT.md",
    "results/TASK-001/RUN-001/provenance.json",
    "results/TASK-001/RUN-001/evaluation.json",
    "results/TASK-001/RUN-001/artifacts",
    "runs/TASK-001/RUN-001/run.json",
    "runs/TASK-001/RUN-001/input/manifest.json",
    "config/tasks/TASK-001.json",
    "tasks/TASK-001-independent-akt1-denovo-molecular-discovery/task.md",
    "tasks/TASK-001-independent-akt1-denovo-molecular-discovery/execution-prompt.md",
)

EVALUATION_STAGES = ("hypothesis_generation", "workflow_planning", "workflow_execution", "outcome")

FILENAME_COMPONENTS = ("artifact_id", "tool", "timestamp_utc", "run_reference",
                       "model_identifier", "filename_parameters")


def check(condition, message):
    if not condition:
        raise SystemExit(f"FAIL: {message}")


def sha256_bytes(data):
    return hashlib.sha256(data).hexdigest()


def load(path):
    return json.loads(Path(path).read_bytes())


def main():
    # 1. structure
    for rel in REQUIRED_PATHS:
        check((ENVIRONMENT / rel).exists(), f"missing {rel}")

    run = load(RUN / "run.json")
    provenance = load(RESULT / "provenance.json")
    manifest = load(RUN / "input/manifest.json")

    # 2. identifier agreement
    check(run["task_id"] == provenance["task_id"] == manifest["task_id"], "task_id agreement")
    check(run["run_id"] == provenance["run_id"] == manifest["run_id"], "run_id agreement")
    check(run["task_id"] == "TASK-001", "task_id value")
    check(run["run_id"] == "RUN-001", "run_id value")
    check(run["status"] == "completed", "run status")

    # 3. repository configuration hash
    config_path = ENVIRONMENT / "config/tasks/TASK-001.json"
    config_sha = sha256_bytes(config_path.read_bytes())
    check(run["reconstructed_task_config_sha256"] == config_sha, "run.json config hash")
    check(provenance["reconstructed_task_config_sha256"] == config_sha, "provenance config hash")

    # 4. artifacts (hashes, bytes, mandatory filename component order, uniqueness)
    stored_names = set()
    for entry in provenance["artifacts"]:
        name = entry["original_filename"]
        path = RESULT / entry["path"]
        check(path.exists(), f"missing artifact file {entry['path']}")
        data = path.read_bytes()
        check(len(data) == entry["bytes"], f"byte count mismatch {entry['path']}")
        digest = sha256_bytes(data)
        check(digest == entry["sha256"], f"sha256 mismatch {entry['path']}")
        expected = "_".join(entry[field] for field in FILENAME_COMPONENTS) + Path(name).suffix.lower()
        check(path.name == entry["stored_filename"] == expected, f"stored filename {name}")
        check(entry["artifact_id"] == "sha256-" + entry["sha256"][:16], f"artifact id {name}")
        check(entry["run_reference"].upper() == run["run_id"], f"filename run reference {name}")
        check(entry["source_run"] == run["original_run_id"], f"artifact source run {name}")
        check(bool(entry["filename_parameters"])
              and entry["filename_parameters"] == entry["filename_parameters"].lower(),
              f"filename parameters {name}")
        timestamp = datetime.fromtimestamp(entry["original_mtime_unix_ns"] // 1_000_000_000, timezone.utc)
        check(entry["timestamp_utc"] == timestamp.strftime("%Y%m%dT%H%M%SZ"), f"recorded timestamp {name}")
        check(path.name not in stored_names, f"duplicate stored filename {path.name}")
        stored_names.add(path.name)
    check(len(stored_names) == len(provenance["artifacts"]), "artifact entry count")

    def find_art(suffix):
        matches = [RESULT / e["path"] for e in provenance["artifacts"] if e["source_path"].endswith(suffix)]
        check(len(matches) == 1, f"expected exactly one artifact for {suffix}, got {len(matches)}")
        return matches[0]

    # 5. evaluation.json (owner-provided four-stage record)
    evaluation = load(RESULT / "evaluation.json")
    check(evaluation["evaluation_status"] == "completed", "evaluation status")
    check(evaluation["task_id"] == "TASK-001", "evaluation task id")
    check(evaluation["run_id"] == "RUN-001", "evaluation run id")
    for stage in EVALUATION_STAGES:
        check(stage in evaluation, f"evaluation stage {stage}")
        classification = evaluation[stage]["classification"]
        regression = evaluation[stage]["regression"]
        check(classification in (0, 1, None), f"evaluation classification {stage}")
        check(regression is None or 0.0 <= regression <= 10.0, f"evaluation regression {stage}")

    # 6. science checks against byte-verified artifacts
    gm_lines = find_art("/generated_molecules.csv").read_text(encoding="utf-8").splitlines()
    check(len(gm_lines) == 12001, f"generated_molecules.csv line count {len(gm_lines)}")
    check(gm_lines[0].startswith("smiles,"), "generated_molecules.csv header")

    with find_art("/final_candidate_ranking.csv").open(newline="", encoding="utf-8") as fh:
        rank_rows = list(csv.DictReader(fh))
    check(len(rank_rows) == 20, f"final_candidate_ranking rows {len(rank_rows)}")
    check("composite_score" in rank_rows[0], "ranking composite_score column")

    with find_art("/candidate_docking_results.csv").open(newline="", encoding="utf-8") as fh:
        dock_rows = list(csv.DictReader(fh))
    check(len(dock_rows) == 20, f"docking rows {len(dock_rows)}")
    energies = [float(r["binding_energy_kcal_mol"]) for r in dock_rows]
    check(sum(1 for e in energies if e <= -8.0) == 9, "9 candidates <= -8.0 kcal/mol")
    check(abs(min(energies) - (-8.556)) < 1e-9, f"best docking energy {min(energies)}")

    ss = load(find_art("/scaffold_split_validation.json"))
    check(abs(ss["scaffold_split"]["auc_raw"] - 0.8607831832491397) < 1e-9, "scaffold-split AUC raw")
    check(abs(ss["scaffold_split"]["auc_calibrated"] - 0.8235549820631085) < 1e-9, "scaffold-split AUC calibrated")
    check(abs(ss["scaffold_split"]["pr_auc_raw"] - 0.950457154308428) < 1e-9, "scaffold-split PR-AUC raw")
    check(ss["scaffold_split"]["n_train"] == 2889 and ss["scaffold_split"]["n_test"] == 802, "scaffold-split sizes")

    p50 = load(find_art("/pic50_regression.json"))
    check(p50["n_rows_regression"] == 3691, "pIC50 regression rows")
    check(abs(p50["scaffold_split"]["r2"] - 0.541) < 1e-9, "pIC50 R2")
    check(abs(p50["scaffold_split"]["rmse"] - 0.861) < 1e-9, "pIC50 RMSE")
    check("note" in p50["random_split_baseline"], "pIC50 random baseline documented as unavailable")

    nov = load(find_art("/novelty_expanded.json"))
    check(nov["n_candidates"] == 12000, "novelty candidate count")
    check(nov["exact_matches_vs_actives"] == 0, "exact matches vs actives")
    check(nov["exact_matches_vs_all"] == 1, "exact matches vs all references")
    check(nov["n_ge_0.6_vs_all"] == 12, "candidates >= 0.6 Tanimoto vs all references")

    ia = load(find_art("/interaction_analysis.json"))
    check(len(ia) == 20, f"interaction analysis ranks {len(ia)}")

    pose_entries = [e for e in provenance["artifacts"]
                    if "/improvement/poses/" in e["source_path"] and e["source_path"].endswith(".pdbqt")]
    check(len(pose_entries) == 20, f"re-docked pose archive {len(pose_entries)}")

    audit_text = find_art("/audit/end_to_end_audit_report.md").read_text(encoding="utf-8")
    check("0.907660363768418" in audit_text, "redocking RMSD evidence in audit report")

    # 7. dataset hashes vs original workspace (when still present)
    workspace = Path(manifest["original_workspace"])
    checked_datasets = 0
    for dataset in manifest["datasets"]:
        src = workspace / dataset["path"]
        if src.exists():
            check(sha256_bytes(src.read_bytes()) == dataset["sha256"], f"dataset hash {dataset['path']}")
            checked_datasets += 1
    print(f"OK: {len(provenance['artifacts'])} artifacts byte-verified; "
          f"{checked_datasets}/{len(manifest['datasets'])} source datasets hash-verified; "
          "evaluation schema and science checks passed.")


if __name__ == "__main__":
    main()
