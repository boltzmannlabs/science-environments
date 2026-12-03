import json, hashlib
p = "/home/boltzmann10/science-environments/environments/antibody_design/results/task_009_trem2_scfv_design/run_001_antibmpnn_matched/run.json"
d = json.load(open(p))
d["status"] = "completed"
d["outcome"] = {
  "status": "completed",
  "summary": "AntiBMPNN 40-generation CDR redesign (run2 doc 6af99b6b9850a93adf67e2fd) gated 40/40 pass, 39 unique; "
             "top-4 evaluated with matched Boltz2 complex predictions (docs 6afafcb5..., 6afafd1e..., 6afafd28..., 6afafd40...); "
             "shortlist cand33/cand10/cand07 (ipTM 0.8051/0.7944/0.7385 vs reference 0.8987); cand13 excluded (ipTM 0.4868). "
             "Bundle at results/.../trem2_results/ per antibody_design_bundle spec.",
  "completed_utc": "2026-11-16T13:15:00Z",
}
d["artifact_links"]["bundle"] = "@results/trem2_results"
st = [
 {"stage_id": "stage_0_verification", "purpose": "reference/target identity verification", "status": "completed",
  "tools": [{"tool": "local python (ANARCI IMGT)", "source": "open_source", "states": {"completed": 1}}]},
 {"stage_id": "stage_1_input_prep", "purpose": "H/L/antigen split PDBs from ref_boltz2.cif", "status": "completed",
  "tools": [{"tool": "local python", "source": "open_source", "states": {"completed": 1}}]},
 {"stage_id": "stage_2_reference_control", "purpose": "Boltz2 control (unmodified scFv + TREM2)", "status": "completed",
  "tools": [{"tool": "Boltz2", "source": "boltzmann", "records": ["doc 6af92bea9030bff416448a17"],
             "outputs": {"iptm": 0.8987, "ptm": 0.9316, "complex_plddt": 0.9424, "pde": 0.3989},
             "states": {"completed": 1}}]},
 {"stage_id": "stage_3_antibmpnn_design", "purpose": "CDR redesign 40 generations (run1 doc zombie; run2 executed)", "status": "completed",
  "tools": [{"tool": "AntiBMPNN", "source": "boltzmann", "records": ["doc 6af99b6b9850a93adf67e2fd (run2)"],
             "parameters": {"chains_to_design": ["H", "L"],
                            "residue_positions_to_design": {"H": "28-35,53-60,99-112", "L (VL-local)": "27-32,50-52,89-97"},
                            "generation_count": 40},
             "outputs": {"value": ["40 paired candidates, 39 unique"]}, "states": {"completed": 1}}]},
 {"stage_id": "stage_4_gates", "purpose": "mask/Cys/length/FR/architecture/pairing gates", "status": "completed",
  "tools": [{"tool": "local python", "source": "open_source",
             "outputs": {"value": ["outputs_antibmpnn_run2/gate_report.json", "candidates_gated.csv"]},
             "states": {"completed": 1}}]},
 {"stage_id": "stage_5_boltz2_top4", "purpose": "matched complex predictions for top-4 candidates", "status": "completed",
  "tools": [{"tool": "Boltz2", "source": "boltzmann",
             "records": ["doc 6afafcb59de6b44b075dfff7 cand10", "doc 6afafd1e445ae94313c45281 cand33",
                         "doc 6afafd28d29658acc3056199 cand07", "doc 6afafd409030bff41644ee91 cand13"],
             "states": {"completed": 4}}],
  "outputs_note": "4 PDBs + confidence JSONs + PAE/PDE/plddt npz in results/raw + structures/"},
 {"stage_id": "stage_6_shortlist_bundle", "purpose": "ranked shortlist 3 + antibody_design_bundle", "status": "completed",
  "tools": [{"tool": "local python", "source": "open_source",
             "outputs": {"value": ["trem2_results/ bundle (fasta, shortlist.csv, metrics.json, benchmark_comparison.csv, reference_comparison.csv, report.md, CHECKSUMS)"]},
             "states": {"completed": 1}}]},
]
d["stages"] = st
json.dump(d, open(p, "w"), indent=1)
print("run.json updated -> completed;", len(st), "stages")
# also update src-side copies references
src_p = "/home/boltzmann10/science-environments/environments/antibody_design/src/task_009_trem2_scfv_design/run_001_antibmpnn_matched"
import os
log = src_p + "/logs/agent_scientist_log.md"
with open(log, "a") as f:
    f.write("""
- [2026-11-16 13:15] Run completed: gates 40/40 pass (39 unique); top-4 Boltz2 matched predictions executed
  (docs 6afafcb5/6afafd1e/6afafd28/6afafd40, all Success, $12 total); shortlist cand33 > cand10 > cand07 by ipTM
  (0.8051/0.7944/0.7385; reference control 0.8987); cand13 excluded (0.4868). Bundle written to
  results/task_009_trem2_scfv_design/run_001_antibmpnn_matched/trem2_results/. Note: run1 AntiBMPNN doc
  6af92bd89850a93adf67dfca never produced output (validation zombie); run2 doc 6af99b6b9850a93adf67e2fd is the
  executed generation of record.
""")
print("log appended")
