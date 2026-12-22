"""Package the archived AKT1 run into results/TASK-001/RUN-001/ (local migration utility).

Copies the run deliverables from the preserved original workspace into artifact
copies named with the repository-mandatory component order
(<artifact_id>_<tool_name>_<timestamp_utc>_<run_reference>_<model_identifier>_<parameters>.<extension>,
see the repository README "Mandatory artifact filename format"), then writes
provenance.json, run.json and the input manifest with real hashes. Original
filenames are retained in the provenance metadata (original_filename field).
Idempotency guard: refuses to overwrite an existing artifact set. No git
operations are performed here.
"""

import hashlib
import json
import shutil
from datetime import datetime, timezone
from pathlib import Path

ENV = Path(__file__).resolve().parents[1]
WORKSPACE = Path("/home/boltzmann15/.sci/profiles/shravani_therapeutics1/workspace/"
                 "independent_akt1_denovo_discovery_20261215")
RESULT = ENV / "results/TASK-001/RUN-001"
ARTIFACTS = RESULT / "artifacts"
RUN_DIR = ENV / "runs/TASK-001/RUN-001"

TASK_ID = "TASK-001"
RUN_ID = "RUN-001"
RUN_REFERENCE = "run-001"           # RUN-001, normalized per the naming rules
SOURCE_RUN = "independent_akt1_denovo_discovery"
MODEL_IDENTIFIER = "glm-5.3-flash"  # owner-reported execution agent model

# (relative source path, tool_name, filename_parameters, note or None)
ARTIFACT_SOURCES = [
    ("hypothesis_generation.md", "agent-scientist", "hypotheses5-falsifiable", None),
    ("research_strategy.md", "agent-scientist", "strategy-n1-n5", None),
    ("dataset_manifest.md", "agent-scientist", "datasets-early-phase",
     "Describes the early phase (1KI6 reuse, SMILES retrieval failures); superseded by the N1 re-run documented in final_research_report.md."),
    ("data_quality_report.md", "agent-scientist", "data-quality-early-phase",
     "Early-phase data-quality record; preserved as failed-execution evidence."),
    ("model_selection_and_configuration.md", "agent-scientist", "model-config-early-phase",
     "Early-phase configuration; final configuration documented in final_research_report.md."),
    ("generated_molecules.csv", "python", "library12000", "12,000-molecule final library (CSV)."),
    ("generated_molecules.sdf", "python", "library12000-structures",
     "12,000-molecule final library (SDF; re-parsed 12,000/12,000 OK)."),
    ("molecular_validity_and_novelty.csv", "python", "validity-novelty-12000",
     "Per-molecule validity, uniqueness and novelty vs references."),
    ("physicochemical_properties.csv", "python", "properties-12000",
     "Per-molecule descriptors with Lipinski/Veber flags."),
    ("target_activity_predictions.csv", "python", "activity-predictions-12000",
     "Per-molecule classifier probability and pIC50 surrogate (ML predictions, not experimental values)."),
    ("target_interaction_results.csv", "agent-scientist", "stale-predocking-stub",
     "STALE pre-docking stub ('docking not executed'); preserved as-is, superseded by docking/candidate_docking_results.csv and interaction_analysis.json."),
    ("final_candidate_ranking.csv", "python", "top20-composite",
     "Top-20 composite ranking (original ranking; see REPORT.md reassessment)."),
    ("hypothesis_evaluation.md", "agent-scientist", "verdicts-h1-h5",
     "Hypothesis verdicts as of 2026-12-15; H3/H4 subsequently refined by the audit and expanded novelty analysis."),
    ("execution_log.md", "agent-scientist", "execution-log", None),
    ("final_research_report.md", "agent-scientist", "report-original-20261215",
     "Original consolidated report; its 12/20 docking claim was audit-corrected to 9/20."),
    ("audit/end_to_end_audit_report.md", "agent-scientist", "audit-end-to-end",
     "End-to-end audit including exact redocking RMSD 0.907660363768418 A."),
    ("audit/verification_log.md", "agent-scientist", "audit-verification-log", None),
    ("audit/final_research_report.md", "agent-scientist", "report-audited",
     "Audit-updated consolidated report."),
    ("improvement/final_improvement_report.md", "agent-scientist", "improvement-report-tasks1-8",
     "Gap-correction tasks 1-8 summary."),
    ("improvement/scaffold_split_validation.json", "python", "scaffold-split-classifier",
     "Scaffold-split classifier re-validation."),
    ("improvement/pic50_regression.json", "python", "pic50-regression-3691",
     "pIC50 surrogate regression metrics (reconstructed from verified log)."),
    ("improvement/novelty_expanded.json", "python", "novelty-refs7439",
     "Expanded novelty vs the 7,439-reference set."),
    ("improvement/interaction_analysis.json", "python", "contacts-rank01-rank20",
     "Distance-cutoff residue contacts for ranks 1-20."),
    ("improvement/md_feasibility_assessment.md", "agent-scientist", "md-feasibility-only",
     "MD feasibility; simulation NOT performed (disk 98% full)."),
    ("improvement/predicted_pIC50_regression.csv", "python", "pic50-predictions-12000",
     "12,000 pIC50 surrogate predictions (pChEMBL-based, not experimental IC50)."),
    ("docking/candidate_docking_results.csv", "vina", "vina-scores-top20",
     "20-candidate docking energies; 9/20 <= -8.0 kcal/mol."),
    ("docking/redock.pdbqt", "vina", "redock-control-0xz",
     "Cognate redocking control pose (RMSD 0.9077 A vs native 0XZ)."),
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


def stored_name(entry_sha, tool, timestamp_utc, parameters, original_filename):
    """Mandatory component order per the repository README naming rules."""
    components = (f"sha256-{entry_sha[:16]}", tool, timestamp_utc, RUN_REFERENCE,
                  MODEL_IDENTIFIER, parameters)
    return "_".join(components) + Path(original_filename).suffix.lower()


def main():
    if ARTIFACTS.exists() and any(ARTIFACTS.iterdir()):
        raise SystemExit(f"REFUSING: {ARTIFACTS} already populated; packaging is not idempotent.")

    missing = [src for src, _, _, _ in ARTIFACT_SOURCES if not (WORKSPACE / src).exists()]
    if missing or not (WORKSPACE / "improvement/poses").exists():
        raise SystemExit(f"REFUSING: missing sources: {missing or 'improvement/poses/'}")

    ARTIFACTS.mkdir(parents=True)
    entries = []

    def package(src_rel, tool, parameters, note=None):
        src = WORKSPACE / src_rel
        data = src.read_bytes()
        digest = sha256_bytes(data)
        original_name = Path(src_rel).name
        stat = src.stat()
        timestamp_utc = datetime.fromtimestamp(stat.st_mtime, timezone.utc).strftime("%Y%m%dT%H%M%SZ")
        name = stored_name(digest, tool, timestamp_utc, parameters, original_name)
        shutil.copyfile(src, ARTIFACTS / name)
        entry = {
            "path": f"artifacts/{name}",
            "original_filename": original_name,
            "stored_filename": name,
            "artifact_id": f"sha256-{digest[:16]}",
            "sha256": digest,
            "bytes": stat.st_size,
            "source_run": SOURCE_RUN,
            "source_path": str(src),
            "tool": tool,
            "timestamp_utc": timestamp_utc,
            "timestamp_basis": "Last write time of the byte-matched original workspace output, UTC to whole seconds",
            "original_mtime_unix_ns": stat.st_mtime_ns,
            "run_reference": RUN_REFERENCE,
            "model_identifier": MODEL_IDENTIFIER,
            "model_role": "Owner-reported execution agent for the run",
            "filename_parameters": parameters,
        }
        if note:
            entry["note"] = note
        entries.append(entry)

    for src_rel, tool, parameters, note in ARTIFACT_SOURCES:
        package(src_rel, tool, parameters, note)

    for pose in sorted((WORKSPACE / "improvement/poses").glob("*.pdbqt")):
        rank_token = pose.stem.split("_")[1]  # candidate_XX_rankYY -> XX
        package(str(pose.relative_to(WORKSPACE)), "vina", f"pose_rank{rank_token}",
                "Corrected re-docked pose exported via vina.write_pose(); replaces the defective meeko intrinsic pose (centered ~0,0,0).")

    config_path = ENV / "config/tasks/TASK-001.json"
    config_sha = sha256_bytes(config_path.read_bytes())

    provenance = {
        "task_id": TASK_ID,
        "run_id": RUN_ID,
        "result_id": "RESULT-RUN-001",
        "config_id": "CFG-TASK-001",
        "config_version": 1,
        "config_path": "../../../config/tasks/TASK-001.json",
        "reconstructed_task_config_sha256": config_sha,
        "reconstructed_task_config_sha256_note": "Hash of the checked-in reconstructed configuration, not of an original resolved runtime configuration.",
        "run_record": "../../../runs/TASK-001/RUN-001/run.json",
        "input_manifest": "../../../runs/TASK-001/RUN-001/input/manifest.json",
        "report": "REPORT.md",
        "benchmark_definition": "../../../benchmark/definitions/BM-001/README.md",
        "benchmark_definition_note": "Benchmark protocol and acceptance criteria; this is a definition document, not a benchmark review and not the structured evaluation record.",
        "evaluation": "evaluation.json",
        "evaluation_note": "Owner-provided four-stage evaluation record (classification 0=Fail/1=Pass; regression 0-10; scores by Shravaniipagare). This is the structured machine-readable evaluation record for the run.",
        "original_workspace": str(WORKSPACE),
        "original_workspace_note": "Preserved original investigation directory; nothing in it was modified during packaging.",
        "historical_execution_evidence": {
            "basis": "Session history of the interactive local run; dates established at day precision only.",
            "preserved_workspace": str(WORKSPACE),
            "note": "The original workspace is unmodified and holds the scripts, logs, structure files and datasets referenced by provenance and the input manifest.",
        },
        "reconstructed_repository_metadata": {
            "config": "config/tasks/TASK-001.json is reconstructed from the task prompt and archived outputs; the original resolved runtime configuration was not archived.",
            "hash_scope": "reconstructed_task_config_sha256 hashes the checked-in reconstructed configuration only.",
        },
        "repository_verification": {
            "command": "python3 environments/akt1-denovo-discovery/scripts/verify_archived_run.py",
            "expected_output": "OK: 47 artifacts byte-verified; 12/12 source datasets hash-verified; evaluation schema and science checks passed.",
            "scope": "Read-only integrity and consistency verification of the archived evidence.",
            "scope_note": "The verifier re-checks recorded hashes, counts and stored metric values against the recorded gates. It does not recompute coordinate-derived RMSD from pose structures, re-run docking, or re-execute the original models.",
        },
        "artifact_naming": {
            "format": "<artifact_id>_<tool_name>_<timestamp_utc>_<run_reference>_<model_identifier>_<parameters>.<extension>",
            "reference": "Repository README, 'Mandatory artifact filename format'",
            "exception_status": "none; the full mandatory component order is applied to every artifact",
            "original_filename_retention": "The original workspace filename is retained in each entry's original_filename field.",
            "filename_parameters_basis": "Descriptive parameters recorded per artifact in the filename_parameters field.",
        },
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
        "task_id": TASK_ID,
        "run_id": RUN_ID,
        "original_run_id": SOURCE_RUN,
        "original_workspace": str(WORKSPACE),
        "manifest_note": "Datasets remain in the preserved original workspace; hashes allow integrity re-checks while the files exist. Empty hash means the file was absent at packaging time.",
        "datasets": datasets,
    }
    (RUN_DIR / "input").mkdir(parents=True, exist_ok=True)
    (RUN_DIR / "input/manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")

    run_record = {
        "task_id": TASK_ID,
        "run_id": RUN_ID,
        "original_run_id": SOURCE_RUN,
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
        "completed_at": "2026-12-17",
        "started_at_note": "Date precision only; derived from session history. See historical_execution_metadata.",
        "completed_at_note": "Date precision only; derived from session history. See historical_execution_metadata.",
        "code_commit": None,
        "resolved_config_sha256": None,
        "historical_execution_metadata": {
            "started_at": {
                "status": "date_precision_only",
                "reason": "Interactive local run; session history establishes the execution date but not a timezone-precise start timestamp.",
            },
            "completed_at": {
                "status": "date_precision_only",
                "reason": "Completion of the eight-task gap-correction pass and final improvement report is established by session history and archived deliverables at day precision.",
            },
            "code_commit": {
                "status": "unavailable",
                "reason": "The original execution predates this repository environment and was run locally without git commits; archived scripts are available by content hash in the preserved workspace.",
            },
            "resolved_config_sha256": {
                "status": "unavailable",
                "reason": "No resolved runtime configuration snapshot was archived. reconstructed_task_config_sha256 hashes the checked-in reconstructed repository configuration.",
            },
            "archived_run_date_label": "2026-12-15",
            "date_basis": "Original task request date and execution dates from session history.",
        },
        "owner": "Shravaniipagare",
        "execution_agent": {"name": "Agent Scientist (Hermes)", "model": MODEL_IDENTIFIER, "provider": "Boltzmann models"},
        "historical_evidence_path": "../../../results/TASK-001/RUN-001/REPORT.md",
    }
    (RUN_DIR / "run.json").write_text(json.dumps(run_record, indent=2) + "\n", encoding="utf-8")

    total_bytes = sum(e["bytes"] for e in entries)
    print(f"packaged {len(entries)} artifacts ({total_bytes} bytes) "
          f"+ {len(datasets)} dataset hashes; provenance.json, run.json and input/manifest.json written.")


if __name__ == "__main__":
    main()
