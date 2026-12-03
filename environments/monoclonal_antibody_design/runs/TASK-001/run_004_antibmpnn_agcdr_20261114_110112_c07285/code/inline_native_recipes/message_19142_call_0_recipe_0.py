import json, hashlib, os
BASE = "/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design"
cfgp = BASE + "/configs/task_001_her2_trastuzumab_interaction_optimization/run_001_antibmpnn_matched.json"
INP = BASE + "/src/task_001_her2_trastuzumab_interaction_optimization/run_001_antibmpnn_matched/inputs"
cfg = json.load(open(cfgp))

def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

def tc(cid, tool, ident, purpose, source, status, inputs, payload=None, params=None, exec_=None, outputs=None, validation=None, fallback=None, model=None):
    d = {"call_id": cid, "tool_name": tool, "actual_identifier": ident, "purpose": purpose,
         "source": source, "model_version": model, "selection_reason": None, "status": status,
         "inputs": inputs, "request_payload": payload, "parameters": params,
         "parameter_descriptions": None, "resources": None, "execution": exec_,
         "outputs": outputs, "validation": validation, "fallback": fallback}
    return d

design_input = INP + "/complex_hl_a_seqres.pdb"
jm = {j["doc_id"]: j for j in json.load(open(INP + "/job_map.json"))["jobs"]}
sub2 = json.load(open(INP + "/boltz2_submissions.json"))
prod = json.load(open(INP + "/prodigy_state_v2.json"))

stages = [
 {"stage_id": "S0_prep", "purpose": "fetch/verify/split 1N8Z; build correctly numbered design input",
  "dependencies": [], "acceptance_criteria": "VH/VL 100% trastuzumab; chains verified; CDR windows computed",
  "status": "complete",
  "tool_calls": [
    tc("S0-1", "stage0_fetch_verify.py", "local python3", "fetch 1N8Z, verify chains/sequences, split Fv/HER2, contact map", "open_source", "complete",
       {"pdb": "inputs/1n8z.pdb (sha256 ed934d36...)"}, None, None,
       {"command": "python3 code/stage0_fetch_verify.py", "log": "stage0_run.log"},
       {"outputs": ["inputs/antibody_fv.pdb", "inputs/antigen_her2.pdb", "inputs/crystal_contacts.csv", "inputs/reference_sequences.json"]},
       "VH/VL 100% match; A=light(214)/B=heavy(220)/C=HER2(581/607)"),
    tc("S0-2", "stage0b_fix_numbering.py", "local python3", "fix per-atom residue numbering bug; rebuild with per-residue numbering + SEQRES + TER/END", "open_source", "complete",
       {"input": "inputs/1n8z.pdb"}, None, {"CROP": "A=107 VL, B=120 VH (variable-domain crop)", "renumber": "per-residue sequential"},
       {"command": "python3 code/stage0b_fix_numbering.py"},
       {"outputs": ["inputs/complex_hl_a_seqres.pdb (sha256 %s)" % sha(design_input)[:16]]},
       "H=VH(120)/L=VL(107)/A=HER2(581); CDR windows verified",
       {"prior_call": "S0-1", "error": "AntiBMPNN x4: Expected exactly one heavy/VHH domain (per-atom numbering made VH=924 residues)", "recovery": "stage0b rewrite", "protocol_difference": None}),
  ]},
 {"stage_id": "S1_design", "purpose": "CDR-only fixed-backbone redesign of trastuzumab Fv", "dependencies": ["S0_prep"],
  "acceptance_criteria": "sequences returned; all edits inside CDR mask; framework identical",
  "status": "complete",
  "tool_calls": [
    tc("S1-a1..a4", "AntiBMPNN", "boltzmann AntiBMPNN", "design attempts 1-4 (rejected inputs)", "boltzmann", "failed",
       {"inputs": ["complex_fv_her2.pdb", "complex_vhvl_her2.pdb", "complex_vhvl_her2_ter.pdb", "fv_vhvl_only.pdb"]},
       {"chains_to_design": ["H", "L"], "generation_count": 40, "residue_positions_to_design": {"H": "31-35,50-65,95-102", "L": "24-34,50-56,89-97"}},
       None, {"doc_ids": ["6af844059de6b44b075d79e0", "6af844589030bff41644751b", "6af844ca9850a93adf67cad5", "6af8453c239a6b9f38beb6dd"], "error": "Expected exactly one heavy/VHH domain; detected 0"},
       None, "terminal failure x4", {"prior_stage": "S0-1", "error": "input numbering", "recovery": "S0-2 rebuild", "reason": "input format", "alternative": "complex_hl_a_seqres.pdb"}),
    tc("S1-control", "AntiBMPNN", "boltzmann AntiBMPNN", "benign control (1MCP) to bisect service vs input fault", "boltzmann", "complete",
       {"input": "inputs/1mcp_control.pdb (340,443 bytes)"}, {"generation_count": 2, "chains_to_design": ["H", "L"], "residue_positions_to_design": {}},
       None, {"doc_id": "6af84579239a6b9f38beb714", "cost_usd": 1}, None, "service healthy; failures were input-format"),
    tc("S1-final", "AntiBMPNN", "boltzmann AntiBMPNN", "winning design run: 40 CDR-redesign generations on fixed 1N8Z Fv backbone", "boltzmann", "complete",
       {"input": "users/68d12a5de5b6a2fdc0e3c443/1794655764557/complex_hl_a_seqres.pdb", "sha256": sha(design_input)},
       {"chains_to_design": ["H", "L"], "generation_count": 40, "residue_positions_to_design": {"H": "31-35,50-65,95-102", "L": "24-34,50-56,89-97"}},
       {"generation_count": "40 candidates within budget", "residue_positions_to_design": "Kabat CDR windows (task constraint: CDR-only)"},
       {"doc_id": "6af8461a9850a93adf67cb88", "experiment_name": "AntiBMPNN - 20261114-112354Z - fb6923", "completed_utc": "~2026-11-14T11:32:07Z"},
       {"outputs": ["inputs/antibmpnn_results.zip (40,806 bytes)"], "validation": "40 sequences; domains H=VH(120) L=VL(107) kappa"}),
  ]},
 {"stage_id": "S2_verify", "purpose": "edit-mask verification, dedupe, candidate table", "dependencies": ["S1_design"],
  "acceptance_criteria": "100% mutations inside mask; framework byte-identical; no new Cys", "status": "complete",
  "tool_calls": [
    tc("S2-1", "stage2_verify_mask.py", "local python3", "position-by-position mask verification + dedupe + liability scan", "open_source", "complete",
       {"input": "inputs/antibmpnn_results.zip"}, None, {"mask": "Kabat CDR windows"},
       {"command": "python3 code/stage2_verify_mask.py"},
       {"outputs": ["inputs/candidates.json (38 unique)"]},
       "40/40 mask-clean; 0 framework violations; 0 new Cys; 2 dup pairs removed; NG/DS/DT motifs inherited from reference"),
  ]},
 {"stage_id": "S3_structure", "purpose": "matched Boltz2 complex prediction: reference + top-8 candidates", "dependencies": ["S2_verify"],
  "acceptance_criteria": "all jobs terminal Success; artifacts downloaded", "status": "complete",
  "tool_calls": [
    tc("S3-ref", "Boltz2", "boltzmann boltz_structure_prediction", "reference complex prediction (trastuzumab VH/VL vs HER2 construct)", "boltzmann", "complete",
       {"Protein_Sequences": "[HER2_construct_607aa, VH_120aa, VL_107aa] (exact in inputs/boltz2_payloads.json[0])"},
       {"Protein_Sequences": None, "DNA_Sequences": [], "RNA_Sequences": [], "SMILES": []},
       None, {"doc_id": "6af84747445ae94313c3a9ae", "account": "users/68d12a5de5b6a2fdc0e3c443 (old key)"},
       {"outputs": ["inputs/boltz2_reference/{pdbs_outputs.zip,outputs.zip,paths.csv}"]},
       "Success; pairwise records rec1=HER2+VH ipTM 0.220, rec2=HER2+VL ipTM 0.340"),
  ]},
]
# candidate boltz2 jobs as one row each
cand_calls = []
for cid, s in sorted(sub2.items()):
    cand_calls.append(tc("S3-%s" % cid, "Boltz2", "boltzmann boltz_structure_prediction",
        "candidate complex prediction %s" % cid, "boltzmann", "complete",
        {"payload": "inputs/boltz2_payloads.json[%s]" % cid}, None, None,
        {"doc_id": s.get("docId"), "account": "users/680f678c1b1d883c92aa706c (new key)"},
        {"outputs": ["inputs/boltz2_candidates/%s/" % cid]}, "Success"))
stages[3]["tool_calls"].extend(cand_calls)

stages.append({"stage_id": "S4_affinity", "purpose": "Prodigy binding-affinity on Boltz2 structures (both records per construct)",
  "dependencies": ["S3_structure"], "acceptance_criteria": "prodigy.csv per construct", "status": "complete",
  "tool_calls": [
    tc("S4-v1", "Prodigy", "boltzmann Prodigy", "v1 submissions with nested pdbs_outputs.zip", "boltzmann", "failed",
       {"input": "pdbs_outputs.zip (nested boltz_pdb/)"}, {"input_path": "users/.../pdbs_outputs.zip", "chain_list": []},
       {"chain_list": "[] = automatic pairwise analysis of uppercase chains"},
       {"doc_ids": [v["doc"] for v in json.load(open(INP + "/prodigy_state.json")).values()], "error": "Signed URL download failed: 404 / no nonempty PDB files at supported archive level"},
       None, "all 9 failed",
       {"prior_call": None, "error": "nested archive level unsupported", "recovery": "flatten zips (PDBs at root)", "reason": "input format", "alternative": "flat zip resubmission, one per job (policy: one corrected resubmission)"}),
    *[tc("S4-%s" % cid, "Prodigy", "boltzmann Prodigy", "flat-zip corrected submission %s" % cid, "boltzmann", "complete",
        {"input": "inputs/prodigy_flat/%s_flat.zip" % cid}, {"input_path": s["folder"], "chain_list": []},
        {"chain_list": "[] automatic pairwise"},
        {"doc_id": s["doc"]}, {"outputs": ["inputs/prodigy/%s/prodigy.csv" % cid]}, "Success") for cid, s in sorted(prod.items())],
  ]})

stages.append({"stage_id": "S5_evaluation", "purpose": "consolidated metrics + artifacts", "dependencies": ["S4_affinity"],
  "acceptance_criteria": "monoclonal.md section-6 artifact set complete", "status": "complete",
  "tool_calls": [
    tc("S5-1", "stage4_extract_confidence.py", "local python3", "Boltz2 confidence extraction", "open_source", "complete",
       {"inputs": "inputs/boltz2_reference/outputs.zip + inputs/boltz2_candidates/*/outputs.zip"}, None, None,
       {"command": "python3 code/stage4_extract_confidence.py"}, {"outputs": ["raw/boltz2_confidence.{json,csv}"]}, None),
    tc("S5-2", "stage6_evaluate.py", "local python3", "Prodigy dG/Kd + epitope recovery + CDR pLDDT", "open_source", "complete",
       {"inputs": "prodigy CSVs + plddt npz + crystal_contacts.csv"}, None,
       {"RT": "0.0019872041 kcal/mol/K", "T": "298.15 K", "epitope": "1N8Z HER2 crystal contacts (16 residues 532-603)"},
       {"command": "python3 code/stage6_evaluate.py"}, {"outputs": ["raw/evaluation.{csv,json}"]}, "9 rows x 20 cols"),
    tc("S5-3", "clash scan", "local python3 (inline)", "interface heavy-atom clashes <2.2 A", "open_source", "complete",
       {"inputs": "pdbs_outputs.zip members"}, None, {"cutoff": "2.2 A heavy-atom pairs"},
       None, {"outputs": ["raw/clash_counts.json"]}, "0-3 per construct"),
    tc("S5-4", "stage7_artifacts.py", "local python3", "candidates/shortlist/fasta/metrics/benchmark/report build", "open_source", "complete",
       {"inputs": "candidates.json + evaluation.json + confidences + clashes"}, None,
       {"rank_key": "mean Prodigy dG -> ipTM rec2 -> fewer mutations (pre-stated)"},
       {"command": "python code/stage7_artifacts.py"},
       {"outputs": ["candidates.csv (38)", "shortlist.csv (8)", "sequences.fasta (78)", "metrics.csv (81 rows)", "benchmark_comparison.csv", "report.md"]},
       "verified counts"),
  ]})

cfg["stages"] = stages
cfg["completion_summary"] = {
    "workflows_designed": 3, "selected": 1, "executed": 1, "not_selected": 1, "not_run": 1,
    "generated": 40, "unique_candidates": 38, "evaluated": 8, "unevaluated": 30,
    "jobs_ledger": "inputs/job_map.json (25 entries)",
    "top_shortlist": "T001-C005 (pre-stated rank key)", "integrative_lead": "T001-C008",
    "remaining": ["Zenodo 4.1 GB archive NEEDS_INPUT", "REF15 scoring not computed (not_comparable protocol)", "no ternary complex record (Boltz2 pairwise scheduling)"],
    "last_update": "2026-11-14T14:10Z"}
cfg["status"] = "complete"
json.dump(cfg, open(cfgp, "w"), indent=2)
print("config stages backfilled:", len(stages), "stages,", sum(len(s["tool_calls"]) for s in stages), "tool_calls")
# validate JSON loads
json.load(open(cfgp)); print("JSON valid")
