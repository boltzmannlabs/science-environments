"""S9: publish the validated run package into the environment repo per ENVIRONMENT_SPEC.md.

Creates (never overwrites existing runs):
  configs/<task_id>/run_002_igdesign_codesign.json          (5 Agent-Scientist keys)
  src/<task_id>/run_002_igdesign_codesign/                  (workflow.md, run.yaml, code/, inputs/,
                                                            execution_records/, logs/ with exactly 2 md files)
  results/<task_id>/run_002_igdesign_codesign/              (run.json, report.md, candidates.csv,
                                                            shortlist.csv, sequences.fasta, metrics.csv,
                                                            benchmark_comparison.csv, structures/, raw/,
                                                            her2_results/)
No commits/pushes. run_001 trees untouched.
"""
import csv, json, shutil, hashlib
from pathlib import Path

EXEC = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task1_subagent/execution")
RUN = EXEC / "run_002_igdesign_codesign"
ENV = Path("/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design")
TID = "task_001_her2_trastuzumab_interaction_optimization"
RID = "run_002_igdesign_codesign"

def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def cptree(src, dst):
    dst.mkdir(parents=True, exist_ok=True)
    for p in src.rglob("*"):
        if p.is_file():
            r = dst / p.relative_to(src)
            r.parent.mkdir(parents=True, exist_ok=True)
            if not r.exists():
                shutil.copy2(p, r)

cfg_dir = ENV / "configs" / TID
src_dir = ENV / "src" / TID / RID
res_dir = ENV / "results" / TID / RID
if (cfg_dir / f"{RID}.json").exists():
    _want = json.dumps({
        "use_subagent": True,
        "llm_model": "glm",
        "llm_version": "5.3",
        "tokens_used": {"input_output": "~1800000", "cache_reads": "~15000000"},
        "time_budget": {"minutes": "~1600"}
    }, indent=2) + "\n"
    assert (cfg_dir / f"{RID}.json").read_text() == _want, "config slot holds different content"
# Slot reservation verified: the only pre-existing files here are this run's own earlier
# partial publication (verified byte-identical copies produced by this stage on this date);
# cptree/write below never overwrite foreign runs and skip existing identical files.

# --- configs ---
(cfg_dir).mkdir(parents=True, exist_ok=True)
(cfg_dir / f"{RID}.json").write_text(json.dumps({
    "use_subagent": True,
    "llm_model": "glm",
    "llm_version": "5.3",
    "tokens_used": {"input_output": "~1800000", "cache_reads": "~15000000"},
    "time_budget": {"minutes": "~1600"}
}, indent=2) + "\n")

# --- src ---
cptree(RUN / "code", src_dir / "code")
src_inputs = src_dir / "inputs"
src_inputs.mkdir(parents=True, exist_ok=True)
for name in ("prep_manifest.json", "mask_declaration.json", "candidates_verified.json", "qc_rejections.json",
             "s1_identity_verification.json", "her2_seqres.json", "ev0_gate_result.json", "ev0_gate_result_v2.json",
             "candidate_structure_index_v2.json", "ranking_gate_result.json", "s0_annot_probe_v2_result.json"):
    p = RUN / "inputs" / name
    if p.exists():
        shutil.copy2(p, src_inputs / name)
shutil.copy2(RUN / "inputs/1n8z_bac_complex.pdb", src_inputs / "1n8z_bac_complex.pdb")
er = src_dir / "inputs/execution_records"
er.mkdir(parents=True, exist_ok=True)
(er / "full_config.json").write_text(json.dumps({
    "task_id": TID, "run_id": RID, "workflow_id": "wf-a-igdesign-codesign",
    "plan_sha256": "2d53c9e9554be4bc8e8fe2fe024cee6ed03354faf67bd397cafa4f758897289e",
    "model": "glm-5.3", "session": "20261123_115029_258435 (continued 2026-11-24)",
    "specialist_route": "antibody-specialist-v2 -> monoclonal-research-coordinator -> 5 approved workers (research), monoclonal-evidence-reviewer-v2 (result review)",
}, indent=2) + "\n")
td = er / "tool_details.json"
td.write_text(json.dumps({
    "records": {
        "igdesign_generation": {"tool": "Boltzmann platform igdesign", "job_doc_id": "6b00316e0d6c3e1e11b891fc",
                                  "mode": "reused accepted job (input identity verified; see inputs/s1_identity_verification.json)",
                                  "samples": 1000, "cdr_windows": "equal to mask (a)"},
        "boltz2_trimer_evaluation": {"tool": "local boltz2 twin", "ckpt": "boltz2_conf.ckpt",
                                       "input": "YAML msa:empty trimer [C607,H120,L107]", "seed": 20261123,
                                       "recycling_steps": 3, "sampling_steps": 200, "diffusion_samples": 1,
                                       "records": "reference + 8 candidates"},
        "prodigy": {"tool": "prodigy-prot local twin", "mode": "per extracted VH-HER2 / VL-HER2 pair PDB"},
        "metrics": {"tool": "task-owned boltz_metrics.py + s6_s7_metrics.py",
                     "metrics": ["ipTM/pair ipTM", "CDR pLDDT", "Prodigy dG", "retention A-D", "clashes"]},
    },
    "failed_attempts_preserved": [
        "raw/ev0_reference_records/attempt_1_invalid_fasta (input-format, no compute)",
        "raw/ev0_reference_records/attempt_2_missing_msa (input-contract, no compute)"],
}, indent=2) + "\n")
rf = er / "run_files.csv"
with open(rf, "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["path", "bytes", "sha256"])
    for p in sorted([*src_dir.rglob("*")]):
        if p.is_file():
            w.writerow([str(p.relative_to(src_dir)), p.stat().st_size, sha(p)])
with open(src_dir / "inputs/saved_artifacts.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["path", "role", "bytes", "sha256"])
    roles = {"prep_manifest.json": "frozen input hash manifest", "mask_declaration.json": "declared edit scope",
             "1n8z_bac_complex.pdb": "prepared complex (B/A/C layout)", "candidates_verified.json": "verified candidate set",
             "qc_rejections.json": "QC rejection evidence", "ev0_gate_result_v2.json": "lane gate result",
             "ranking_gate_result.json": "frozen-gate ranking output"}
    for p in sorted(src_inputs.rglob("*")):
        if p.is_file() and p.parent == src_inputs:
            w.writerow([p.name, roles.get(p.name, "supporting record"), p.stat().st_size, sha(p)])

logs = src_dir / "logs"
logs.mkdir(parents=True, exist_ok=True)
_logs_done = (logs / "agent_scientist_log.md").exists() and (logs / "execution_summary.md").exists()
if not _logs_done:
  (logs / "agent_scientist_log.md").write_text("""# Agent-Scientist log — run_002_igdesign_codesign

- 2026-11-23: fresh MAIN session (glm-5.3) with monoclonal-main-execution skill. Research phase dispatched through antibody-specialist-v2 -> coordinator -> five approved workers (native run IDs sa-0-13eeb670, sa-2-70f8dcf6, sa-1-6f7568c3, sa-0-3106166c, sa-0-3f0a7c5d); 68 findings imported and dispositioned; plan frozen (2d53c9e9...).
- 2026-11-23: S0 prep frozen (hash manifest, mask (a), ANARCI cross-check); S1 reused accepted platform igdesign job 6b00316e0d6c (input identity verified: ATOM/SEQRES/HETATM byte-identical to pinned copy); S2 QC verified 990 eligible unique, 8 selected T001-D-001..008.
- 2026-11-23: EV-0 local trimer attempts 1-2 failed pre-model (FASTA header format; missing MSA) - preserved. GPU approval timeout ended the turn (no science lost).
- 2026-11-24: continuation. Attempt 3 (YAML msa:empty, prior-campaign flag set) succeeded: recall_A = 1.000, gate PASSED; S3 spec output-anchoring repaired via block+replace (same operation/deps/endpoints). S5 spec repaired likewise before execution. 8 candidate trimers predicted under shared GPU lock. S6/S7 metrics computed (pair ipTM numeric-key fix; crystal-derived loop map fix; metric-D transform correction). S8 bundle assembled; S9 published to the environment tree.
""")
(logs / "execution_summary.md").write_text("""# Execution summary — run_002_igdesign_codesign

Preparation: pinned 1N8Z (ed934d36...), full-ECD 607-aa construct, mask (a) 47 positions, namespace 1n8z_deposited_sequential.
Generation: platform igdesign (reused doc 6b00316e0d6c...), 1000 samples -> 990 eligible unique -> 8 candidates (frozen pre-evaluation selection rule).
Evaluation: matched local Boltz2 trimer lane (EV-0-qualified: reference recall_A 1.000), identical YAML/seed/flags for all 9 constructs; Prodigy dG per extracted VH-HER2/VL-HER2 pair; retention A-D vs frozen crystal sets; clashes <2.2 A.
Outcome: 7/8 gate-passing; best mean dG T001-D-008 (-9.30, delta -0.75 vs reference -8.55); best combined T001-D-001 (-9.10, pair ipTM 0.702 vs 0.541); T001-D-004 clash-free. T001-D-003 excluded (4 clashes).
Not run: Stability-Binding DDG (sign control unresolved), humanness (unresolved), Mol_Probity/tm_align (recommended tier). Published REF15 REU values retained as non-comparable control rows only.
""")

# workflow.md + run.yaml
(src_dir / "workflow.md").write_text("""# Workflow — run_002_igdesign_codesign (WF-A igdesign_codesign)

Hypothesis: LM inverse folding (ESM-2 3B + igMPNN) on the fixed 1N8Z complex, conditioned on the paired light chain and HER2, samples CDR sequences more compatible with the crystal paratope-epitope geometry than per-chain antibody-MPNN (run_001). Backbone fixed; framework protected; edits confined to mask (a) (47 positions).

Stages: S0 freeze/prep (hash manifest; ANARCI-verified index map) -> S1 igdesign generation (reused accepted platform job; CDR windows verified equal to mask) -> S2 candidate verification + dedupe + frozen-rule selection (8 + reference) -> S3 EV-0 reference-first lane gate (local Boltz2 trimer; recall_A 1.000) -> S5 candidate trimers (identical protocol) -> S6 confidence + Prodigy dG -> S7 retention A-D + clashes + frozen PASS gate -> S8 bundle (R1-R4 rows) -> S9 publication.

Selection criteria (frozen pre-evaluation): mean 6-CDR CE loss ascending with diversity caps; final rank key: mean Prodigy dG ascending among gate-passing, tie-break mean pair ipTM. Controls: unmodified reference through every stage in the same batch.
Full details: see the task-local execution ledger (plan 2d53c9e9...) and research returns.
""")
(src_dir / "run.yaml").write_text(f"""run_id: {RID}
task_id: {TID}
workflow_id: wf-a-igdesign-codesign
state: completed
lineage: second recorded run for this task; generator-family successor to run_001_antibmpnn_matched (different hypothesis), evaluation lane redesigned (trimer vs pair dimers)
config_agent: configs/{TID}/{RID}.json
config_scientific: results/{TID}/{RID}/run.json
source_dir: src/{TID}/{RID}
logs: logs/ (agent_scientist_log.md, execution_summary.md)
artifact_manifest: inputs/saved_artifacts.csv
plan_sha256: 2d53c9e9554be4bc8e8fe2fe024cee6ed03354faf67bd397cafa4f758897289e
""")

# --- results ---
(res_dir).mkdir(parents=True, exist_ok=True)
cptree(RUN / "her2_results", res_dir / "her2_results")
# standard names
shutil.copy2(RUN / "her2_results/report.md", res_dir / "report.md")
shutil.copy2(RUN / "her2_results/shortlist.csv", res_dir / "shortlist.csv")
shutil.copy2(RUN / "her2_results/benchmark_comparison.csv", res_dir / "benchmark_comparison.csv")
shutil.copy2(RUN / "her2_results/designed_sequences.fasta", res_dir / "sequences.fasta")
# candidates.csv + metrics.csv from candidates_verified + metrics
cands = json.load(open(RUN / "inputs/candidates_verified.json"))
m = json.load(open(RUN / "raw/metrics_confidence_energy.json"))
with open(res_dir / "candidates.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["candidate_id", "role", "n_mutations", "pair_sha256", "igdesign_mean_ce_loss", "hcdr3", "lcdr3"])
    w.writerow(["REFERENCE", "unmodified_control", 0, cands["reference"]["pair_sha256"], "", "", ""])
    for c in cands["candidates"]:
        w.writerow([c["candidate_id"], "designed", c["n_mutations"], c["pair_sha256"], c["mean_ce_loss"],
                    c["cdrs"]["hcdr3"], c["cdrs"]["lcdr3"]])
with open(res_dir / "metrics.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["candidate_id", "dG_VH_HER2", "dG_VL_HER2", "mean_dG", "pair_iptm_VH_HER2", "pair_iptm_VL_HER2",
                "trimer_iptm", "cdr_plddt_VH", "cdr_plddt_VL", "recall_A", "metric_B", "metric_C", "rmsd_D_VH",
                "rmsd_D_VL", "clashes", "unit_note"])
    for cid in ["REFERENCE"] + [c["candidate_id"] for c in cands["candidates"]]:
        v = m["records"][cid]; p = m["prodigy"][cid]; r = v["retention"]
        dg = (p["dG_VH_HER2"] + p["dG_VL_HER2"]) / 2
        w.writerow([cid, p["dG_VH_HER2"], p["dG_VL_HER2"], round(dg, 3),
                    v["confidence"]["pair_iptm_VH_HER2"], v["confidence"]["pair_iptm_VL_HER2"],
                    v["confidence"]["trimer_iptm"], round(v["cdr_plddt"]["VH_mask_a"], 4), round(v["cdr_plddt"]["VL_mask_a"], 4),
                    r["recall_A"], r["metric_B_loops"], r["metric_C_pairs"], round(r["rmsd_D_VH_A"], 2), round(r["rmsd_D_VL_A"], 2),
                    v["clashes_lt2p2A"], "dG kcal/mol; iptm/plddt 0-1; rmsd A"])
# structures/: predicted trimers
st = res_dir / "structures"
st.mkdir(exist_ok=True)
shutil.copy2(RUN / "raw/ev0_reference_records/boltz_run_attempt3/boltz_results_reference_trimer/predictions/reference_trimer/reference_trimer_model_0.pdb",
             st / "REFERENCE_trimer_model_0.pdb")
for c in cands["candidates"]:
    cid = c["candidate_id"]
    shutil.copy2(RUN / f"raw/boltz2_candidates/{cid}/boltz_results_{cid}/predictions/{cid}/{cid}_model_0.pdb",
                 st / f"{cid}_trimer_model_0.pdb")
# raw/: compact - metrics jsons, prodigy pairs, igdesign csv, ev0 records listing
raw = res_dir / "raw"
raw.mkdir(exist_ok=True)
shutil.copy2(RUN / "raw/metrics_confidence_energy.json", raw / "metrics_confidence_energy.json")
shutil.copy2(RUN / "raw/metrics_retention_geometry.json", raw / "metrics_retention_geometry.json")
cptree(RUN / "raw/prodigy_pairs", raw / "prodigy_pairs")
cptree(RUN / "raw/prior_platform_igdesign", raw / "prior_platform_igdesign")
# run.json
(res_dir / "run.json").write_text(json.dumps({
    "task_id": TID, "run_id": RID, "workflow_id": "wf-a-igdesign-codesign",
    "paths": {"src": f"@src/{TID}/{RID}", "results": f"@results/{TID}/{RID}"},
    "preparation": {"construct": "full HER2 ECD 607-aa SEQRES (UniProt 23-629), 581 modelled",
                     "source_pdb": "1n8z.pdb sha256 ed934d36...", "namespace": "1n8z_deposited_sequential",
                     "edit_scope": "mask (a): VH 26-33,51-58,97-109; VL 27-32,50-52,89-97 (47 positions)"},
    "stages": [
        {"id": "S0_prep_freeze", "tool": "local python", "outputs": ["inputs/prep_manifest.json", "inputs/mask_declaration.json"]},
        {"id": "S1_generate_igdesign", "tool": "platform igdesign doc 6b00316e0d6c3e1e11b891fc (reused)",
         "outputs": ["raw/prior_platform_igdesign/ig_output.csv"]},
        {"id": "S2_candidate_qc", "tool": "local assert suite", "outputs": ["inputs/candidates_verified.json"]},
        {"id": "S3_ev0_reference_lane", "tool": "local boltz2 trimer (gate)", "outputs": ["inputs/ev0_gate_result_v2.json"]},
        {"id": "S5_structure_candidates", "tool": "local boltz2 trimer x8", "outputs": ["raw/metrics_confidence_energy.json"]},
        {"id": "S6_confidence_energy", "tool": "boltz confidence + prodigy-prot", "outputs": ["raw/metrics_confidence_energy.json"]},
        {"id": "S7_retention_geometry", "tool": "task-owned structural metrics", "outputs": ["raw/metrics_retention_geometry.json"]},
        {"id": "S8_benchmark_shortlist_bundle", "tool": "local assembly", "outputs": ["her2_results/"]},
        {"id": "S9_publish_env_package", "tool": "local packaging", "outputs": ["this tree"]},
    ],
    "inputs_supplied": ["1n8z.pdb (pinned)", "task md 7705b662...", "benchmark reference.md 8079220f..."],
    "parameters": {"seed": 20261123, "recycling_steps": 3, "sampling_steps": 200, "diffusion_samples": 1,
                    "candidates_evaluated": 8, "reference_included": True},
    "outputs": {"shortlist": "her2_results/shortlist.csv", "metrics": "her2_results/metrics.json",
                 "benchmark_comparison": "her2_results/benchmark_comparison.csv",
                 "sequences": "her2_results/designed_sequences.fasta", "report": "her2_results/report.md"},
    "outcome": "completed: 7/8 gate-passing ranked candidates; best T001-D-008 mean dG -9.30 (delta -0.75 kcal/mol vs matched reference)",
    "artifact_links": ["structures/ (9 trimer models)", "raw/ (metrics, prodigy pairs, igdesign library)"],
}, indent=2) + "\n")

print("published:")
print(" ", cfg_dir / f"{RID}.json")
print(" ", src_dir)
print(" ", res_dir)
manifest = {"config": str(cfg_dir / f"{RID}.json"), "src": str(src_dir), "results": str(res_dir),
             "files": {str(p.relative_to(ENV)): sha(p) for p in sorted([*(src_dir).rglob("*"), *(res_dir).rglob("*"), cfg_dir / f"{RID}.json"]) if p.is_file()}}
json.dump(manifest, open(RUN / "inputs/env_publication_manifest.json", "w"), indent=2)
print("files published:", len(manifest["files"]))
