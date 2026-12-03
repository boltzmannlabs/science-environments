import json, hashlib, os
A = "$A"; T = "$T"
# tool_details.json
tools = {
 "T01": {"tool": "AntiBMPNN (Boltzmann platform)", "doc_id": "6afb34bb7fc9c7f56da82672", "experiment_name": "AntiBMPNN - 20261116-165210Z - 8bca1a", "scope": "hcdr3only", "samples": 100, "temperature": 0.1, "input_pdb": "5i5k_HLB uploaded (fixed backbone)", "outputs": "raw/antibmpnn_hcdr3only_results.csv (+metrics)", "status": "Success, terminal confirmed"},
 "T02": {"tool": "AntiBMPNN (Boltzmann platform)", "doc_id": "6afb34cbdc1d60e5b46010d6", "experiment_name": "AntiBMPNN - 20261116-165225Z - 44f8ed", "scope": "hcdr123", "samples": 100, "temperature": 0.1, "input_pdb": "5i5k_HLB uploaded (fixed backbone)", "outputs": "raw/antibmpnn_hcdr123_results.csv (+metrics)", "status": "Success, terminal confirmed"},
 "T03": {"tool": "Boltz2 (Boltzmann platform)", "purpose": "native reference Fv prediction", "doc_id": "6afb3c52dc1d60e5b460120e", "experiment_name": "Boltz-2 - 20261116-172432Z - b095d6", "outputs": "raw/boltz2/boltz2_native_model_0.pdb", "mean_plddt_bfactor": 96.37, "status": "Success, terminal confirmed"},
 "T04": {"tool": "Boltz2 (Boltzmann platform)", "purpose": "ab_hcdr123_s065", "doc_id": "6afb3c747426d09ad749d3c8", "outputs": "raw/boltz2/boltz2_ab_hcdr123_s065_model_0.pdb", "status": "Success"},
 "T05": {"tool": "Boltz2 (Boltzmann platform)", "purpose": "ab_hcdr3only_s045", "doc_id": "6afb3c9775ff2e0d02e6ec64", "outputs": "raw/boltz2/boltz2_ab_hcdr3only_s045_model_0.pdb", "status": "Success"},
 "T06": {"tool": "Boltz2 (Boltzmann platform)", "purpose": "ig_hcdr123_s069", "doc_id": "6afb3ca5c3dde753301b1a9e", "outputs": "raw/boltz2/boltz2_ig_hcdr123_s069_model_0.pdb", "status": "Success"},
 "T07": {"tool": "Boltz2 (Boltzmann platform)", "purpose": "ig_hcdr123_s063", "doc_id": "6afb3cb4ef7b50fcff15bec7", "outputs": "raw/boltz2/boltz2_ig_hcdr123_s063_model_0.pdb", "status": "Success"},
 "T08": {"tool": "Boltz2 (Boltzmann platform)", "purpose": "ig_hcdr3_s002", "doc_id": "6afb3cc27fc9c7f56da828d2", "outputs": "raw/boltz2/boltz2_ig_hcdr3_s002_model_0.pdb", "status": "Success"},
 "T09": {"tool": "Boltz2 (Boltzmann platform)", "purpose": "ig_hcdr3_s031 ORIGINAL (excluded deviation: VH pos98 Y-vs-W transcription error)", "doc_id": "6afb3cd1ef7b50fcff15bed4", "outputs": "raw/boltz2/boltz2_ig_hcdr3_s031_deviation_model_0.pdb (archived, excluded)", "status": "Success but EXCLUDED from analysis"},
 "T10": {"tool": "Boltz2 (Boltzmann platform)", "purpose": "ig_hcdr3_s031 CORRECTED (programmatic submit from selected_candidates.json, sha16 e0d9bae97362845b)", "doc_id": "6afb4636c3dde753301b1c12", "job_name": "task-structurepred-boltz2tvxfl", "outputs": "raw/boltz2/boltz2_ig_hcdr3_s031_model_0.pdb", "identity_verified": "VH/VL match selected_candidates.json", "status": "Success, terminal confirmed"},
 "T11": {"tool": "ESMFold v0 3B (local, fair-esm 2.0.1, fp32, 4 recycles)", "purpose": "matched second predictor track: native + 6 candidates", "venv": "/home/boltzmann10/anaconda3/envs/igdesign", "outputs": "structures/esmfold/esmfold_*.pdb (7 models)", "native_mean_plddt": 88.11, "status": "completed ALL DONE"},
}
json.dump(tools, open("$TS1/inputs/execution_records/tool_details.json","w"), indent=1)
# observable events
events = [
 ("2026-11-16T16:52Z","submitted AntiBMPNN hcdr3only doc 6afb34bb7fc9c7f56da82672"),
 ("2026-11-16T16:52Z","submitted AntiBMPNN hcdr123 doc 6afb34cbdc1d60e5b46010d6"),
 ("2026-11-16T17:21Z","AntiBMPNN hcdr3only terminal Success; results downloaded+verified 100 rows, constraints 200/200"),
 ("2026-11-16T17:22Z","AntiBMPNN hcdr123 terminal Success; results downloaded+verified 100 rows, constraints 200/200"),
 ("2026-11-16T17:24Z","selection: 6 candidates + native from frozen rule (top-2/pool by AAR sum)"),
 ("2026-11-16T17:24Z..17:26Z","submitted 7 Boltz2 jobs (native + 6 candidates)"),
 ("2026-11-16T18:06Z","independent literal audit: s031 original request had VH pos98 Y vs intended W; job EXCLUDED"),
 ("2026-11-16T18:11Z","corrected s031 submitted programmatically (doc 6afb4636c3dde753301b1c12), pre-submit assertions passed"),
 ("2026-11-16T18:18Z","all 7 Boltz2 jobs terminal Success; outputs downloaded; 7/7 identity checks PASS"),
 ("2026-11-16T18:24Z","ESMFold track completed (7 models, native pLDDT 88.11); matched scRMSD analysis computed"),
 ("2026-11-16T18:27Z","benchmark comparison computed: native Boltz2 Fv scRMSD vs crystal 1.161 A; ESMFold 1.266 A (released ESMFold row 1.204 A)"),
]
with open("$TS1/inputs/execution_records/observable_events.jsonl","w") as f:
    for t,e in events: f.write(json.dumps({"utc":t,"event":e})+"\n")
print("run_001 records written")
