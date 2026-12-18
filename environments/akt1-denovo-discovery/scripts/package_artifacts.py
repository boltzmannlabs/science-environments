"""Package the archived AKT1 run into results/TASK-001/RUN-001/ (local migration utility).

Copies the run deliverables from the preserved original workspace into
sha256-named artifact copies, then writes provenance.json, run.json and the
input manifest with real hashes. Idempotency guard: refuses to overwrite an
existing artifact set. No git operations are performed here.
"""

import hashlib
import json
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path

ENV = Path(__file__).resolve().parents[1]
WORKSPACE = Path("/home/boltzmann15/.sci/profiles/shravani_therapeutics1/workspace/"
                 "independent_akt1_denovo_discovery_20261215")
RESULT = ENV / "results/TASK-001/RUN-001"
ARTIFACTS = RESULT / "artifacts"
RUN_DIR = ENV / "runs/TASK-001/RUN-001"

MODEL = "glm-5.3-flash"

# (relative source path, tool, note or None)
ARTIFACT_SOURCES = [
    ("hypothesis_generation.md", "agent-scientist", None),
    ("research_strategy.md", "agent-scientist", None),
    ("dataset_manifest.md", "agent-scientist",
     "Describes the early phase (1KI6 reuse, SMILES retrieval failures); superseded by the N1 re-run documented in final_research_report.md."),
    ("data_quality_report.md", "agent-scientist",
     "Early-phase data-quality record; preserved as failed-execution evidence."),
    ("model_selection_and_configuration.md", "agent-scientist",
     "Early-phase configuration; final configuration documented in final_research_report.md."),
    ("generated_molecules.csv", "python", "12,000-molecule final library (CSV)."),
    ("generated_molecules.sdf", "python", "12,000-molecule final library (SDF; re-parsed 12,000/12,000 OK)."),
    ("molecular_validity_and_novelty.csv", "python", "Per-molecule validity, uniqueness and novelty vs references."),
    ("physicochemical_properties.csv", "python", "Per-molecule descriptors with Lipinski/Veber flags."),
    ("target_activity_predictions.csv", "python",
     "Per-molecule classifier probability and pIC50 surrogate (ML predictions, not experimental values)."),
    ("target_interaction_results.csv", "agent-scientist",
     "STALE pre-docking stub ('docking not executed'); preserved as-is, superseded by docking/candidate_docking_results.csv and interaction_analysis.json."),
    ("final_candidate_ranking.csv", "python", "Top-20 composite ranking (original ranking; see REPORT.md reassessment)."),
    ("hypothesis_evaluation.md", "agent-scientist",
     "Hypothesis verdicts as of 2026-12-15; H3/H4 subsequently refined by the audit and expanded novelty analysis."),
    ("execution_log.md", "agent-scientist", None),
    ("final_research_report.md", "agent-scientist",
     "Original consolidated report; its 12/20 docking claim was audit-corrected to 9/20."),
    ("audit/end_to_end_audit_report.md", "agent-scientist",
     "End-to-end audit including exact redocking RMSD 0.907660363768418 A."),
    ("audit/verification_log.md", "agent-scientist", None),
    ("audit/final_research_report.md", "agent-scientist", "Audit-updated consolidated report."),
    ("improvement/final_improvement_report.md", "agent-scientist", "Gap-correction tasks 1-8 summary."),
    ("improvement/scaffold_split_validation.json", "python", "Scaffold-split classifier re-validation."),
    ("improvement/pic50_regression.json", "python", "pIC50 surrogate regression metrics (reconstructed from verified log)."),
    ("improvement/novelty_expanded.json", "python", "Expanded novelty vs the 7,439-reference set."),
    ("improvement/interaction_analysis.json", "python", "Distance-cutoff residue contacts for ranks 1-20."),
    ("improvement/md_feasibility_assessment.md", "agent-scientist", "MD feasibility; simulation NOT performed (disk 98% full)."),
    ("improvement/predicted_pIC50_regression.csv", "python", "12,000 pIC50 surrogate predictions (pChEMBL-based, not experimental IC50)."),
    ("docking/candidate_docking_results.csv", "vina", "20-candidate docking energies; 9/20 <= -8.0 kcal/mol."),
    ("docking/redock.pdbqt", "vina", "Cognate redocking control pose (RMSD 0.9077 A vs native 0XZ)."),
]

DATASET_SOURCES = [
    ("data/chembl_activities.csv", "ChEMBL CHEMBL4282 activity records (deduplicated)."),
    ("data/chembl_activities.json", "Raw ChEMBL API response."),
    ("data/reference_smiles.json", "7,439 unique valid reference SMILES."),
    ("data/actives_reference_complete.json", "2,823 AKT1 actives (pChEMBL >= 6)."),
    ("data/actives_reference_more.json", "Intermediate actives fetch."),
    ("data/actives_reference.json", "Intermediate actives fetch."),
    ("data/chembl_smiles_map.json", "SMILES batch-retrieval result (empty; documented limitation)."),
    ("intermediate/full_pool.csv", "Pre-filter generation pool."),
    ("docking/4GV1.cif", "AKT1 receptor structure (mmCIF, AZD5363-bound)."),
    ("docking/4GV1_protein.pdbqt", "Prepared receptor for docking."),
    ("docking/4GV1_0XZ.sdf", "Cognate ligand AZD5363 (0XZ)."),
    ("docking/redock.pdbqt", "Redocking control pose."),
]


def sha256_bytes(data):
    return hashlib.sha256(data).hexdigest()


def main():
    if ARTIFACTS.exists() and any(ARTIFACTS.iterdir()):
        raise SystemExit(f"REFUSING: {ARTIFACTS} already populated; packaging is not idempotent.")

    missing = [src for src, _, _ in ARTIFACT_SOURCES if not (WORKSPACE / src).exists()]
    if missing or not (WORKSPACE / "improvement/poses").exists():
        raise SystemExit(f"REFUSING: missing sources: {missing or 'improvement/poses/'}")

    ARTIFACTS.mkdir(parents=True)
    entries = []

    def package(src_rel, tool, note=None):
        src = WORKSPACE / src_rel
        data = src.read_bytes()
        digest = sha256_bytes(data)
        original_name = Path(src_rel).name
        stored = f"sha256-{digest[:16]}_{original_name}"
        shutil.copyfile(src, ARTIFACTS / stored)
        stat = src.stat()
        entry = {
            "path": f"artifacts/{stored}",
            "original_filename": original_name,
            "stored_filename": stored,
            "artifact_id": f"sha256-{digest[:16]}",
            "sha256": digest,
            "bytes": stat.st_size,
            "source_path": str(src),
            "tool": tool,
            "timestamp_utc": datetime.fromtimestamp(stat.st_mtime, timezone.utc).strftime("%Y%m%dT%H%M%SZ"),
            "original_mtime_unix_ns": stat.st_mtime_ns,
            "model_identifier": MODEL,
            "model_role": "Owner-reported execution agent for the run",
        }
        if note:
            entry["note"] = note
        entries.append(entry)

    for src_rel, tool, note in ARTIFACT_SOURCES:
        package(src_rel, tool, note)

    for pose in sorted((WORKSPACE / "improvement/poses").glob("*.pdbqt")):
        package(str(pose.relative_to(WORKSPACE)), "vina",
                "Corrected re-docked pose exported via vina.write_pose(); replaces the defective meeko intrinsic pose (centered ~0,0,0).")

    config_path = ENV / "config/tasks/TASK-001.json"
    config_sha = sha256_bytes(config_path.read_bytes())

    provenance = {
        "task_id": "TASK-001",
        "run_id": "RUN-001",
        "result_id": "RESULT-RUN-001",
        "config_id": "CFG-TASK-001",
        "config_version": 1,
        "config_path": "../../../config/tasks/TASK-001.json",
        "reconstructed_task_config_sha256": config_sha,
        "reconstructed_task_config_sha256_note": "Hash of the checked-in reconstructed configuration, not of an original resolved runtime configuration.",
        "run_record": "../../../runs/TASK-001/RUN-001/run.json",
        "input_manifest": "../../../runs/TASK-001/RUN-001/input/manifest.json",
        "report": "REPORT.md",
        "benchmark": "../../../benchmark/definitions/BM-001/README.md",
        "evaluation": "evaluation.json",
        "evaluation_note": "Owner-provided four-stage evaluation record (classification 0=Fail/1=Pass; regression 0-10; scores by Shravaniipagare).",
        "original_workspace": str(WORKSPACE),
        "original_workspace_note": "Preserved original investigation directory; nothing in it was modified during packaging.",
        "preserved_defects": [
            "docking/candidates/candidate_*.pdbqt in the original workspace contain meeko-prepared INTRINSIC poses (centered ~0,0,0), not docked poses; corrected re-docked poses are archived here from improvement/poses/.",
            "target_interaction_results.csv (archived here) is a stale pre-docking stub; superseded by the docking results and interaction analysis.",
            "final_research_report.md (root) reports 12/20 candidates <= -8.0 kcal/mol; the audit-corrected value is 9/20.",
        ],
        "artifacts": entries,
    }
    (RESULT / "provenance.json").write_text(json.dumps(provenance, indent=2) + "\n", encoding="utf-8")

    datasets = []
    for rel, role in DATASET_SOURCES:
        src = WORKSPACE / rel
        if not src.exists():
            datasets.append({"path": rel, "sha256": None, "bytes": None, "role": role,
                             "note": "source file not present at packaging time"})
            continue
        data = src.read_bytes()
        datasets.append({"path": rel, "sha256": sha256_bytes(data), "bytes": len(data), "role": role})

    manifest = {
        "task_id": "TASK-001",
        "run_id": "RUN-001",
        "original_run_id": "independent_akt1_denovo_discovery",
        "original_workspace": str(WORKSPACE),
        "manifest_note": "Datasets remain in the preserved original workspace; hashes allow integrity re-checks while the files exist. Empty hash means the file was absent at packaging time.",
        "datasets": datasets,
    }
    (RUN_DIR / "input").mkdir(parents=True, exist_ok=True)
    (RUN_DIR / "input/manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")

    run_record = {
        "task_id": "TASK-001",
        "run_id": "RUN-001",
        "original_run_id": "independent_akt1_denovo_discovery",
        "config_id": "CFG-TASK-001",
        "config_version": 1,
        "reconstructed_task_config_sha256": config_sha,
        "reconstructed_task_config_sha256_note": "Hash of the checked-in reconstructed configuration, not of an original resolved runtime configuration.",
        "config_path": "../../../config/tasks/TASK-001.json",
        "task_path": "../../../tasks/TASK-001-independent-akt1-denovo-molecular-discovery/task.md",
        "input_manifest": "input/manifest.json",
        "result_path": "../../../results/TASK-001/RUN-001",
        "status": "completed",
        "status_basis": "archived workspace deliverables, end-to-end audit and gap-correction verification; limitations retained (MD not performed, random-split regression baseline unavailable, no experimental validation)",
        "started_at": "2026-12-15",
        "started_at_basis": "Date of the original task request and first execution (session history; date precision).",
        "completed_at": "2026-12-17",
        "completed_at_basis": "Completion of the eight-task gap-correction pass and final improvement report (session history; date precision).",
        "code_commit": None,
        "code_commit_note": "Local-only working tree per owner instruction (no commits created).",
        "resolved_config_sha256": None,
        "resolved_config_sha256_note": "No resolved runtime configuration snapshot was archived; the interactive run predates this repository environment.",
        "owner": "Shravaniipagare",
        "execution_agent": {"name": "Agent Scientist (Hermes)", "model": MODEL, "provider": "Boltzmann models"},
        "historical_evidence_path": "../../../results/TASK-001/RUN-001/REPORT.md",
    }
    (RUN_DIR / "run.json").write_text(json.dumps(run_record, indent=2) + "\n", encoding="utf-8")

    total_bytes = sum(e["bytes"] for e in entries)
    print(f"packaged {len(entries)} artifacts ({total_bytes} bytes) "
          f"+ {len(datasets)} dataset hashes; provenance.json, run.json and input/manifest.json written.")


if __name__ == "__main__":
    main()
