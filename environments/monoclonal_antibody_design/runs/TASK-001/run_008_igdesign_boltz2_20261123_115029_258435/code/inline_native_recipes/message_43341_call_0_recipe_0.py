import json, hashlib
from pathlib import Path
R = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task1_subagent/execution")
g = json.load(open(R / "run_002_igdesign_codesign/inputs/ev0_gate_result.json"))
print(json.dumps(g["retention_metrics"], indent=1))
print("gate:", g["gate"])
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
ev = {
  "outcome": "success",
  "summary": "S3 EV-0 reference-first lane gate PASSED on attempt 3 (local boltz2 trimer). Lane decision verified: local boltz2_conf trimer [C=HER2 607, H=VH 120, L=VL 107] returned a genuine three-chain structure with deposited-aligned HER2 numbering (581/581 modelled CA match), unlike the platform pair lane (AG-008 evidence: pairwise dimers only). Gate: recall_A = 1.000 (all 19 crystal <5A epitope residues recovered in the predicted antibody-HER2 interface) > 0 required. Lane-qualification context for the reference: metric C pair recovery 0.500 (23.5/47 -> 23 pairs + countable), HER2 CA RMSD to crystal 3.99 A, antibody VH/VL CA RMSD after HER2 superposition recorded, 1 heavy-atom clash <2.2A, trimer ipTM 0.5423. Two pre-model input-format failures preserved (attempt_1 invalid FASTA headers; attempt_2 missing MSA - resolved with the proven YAML msa:empty route and the exact prior-campaign flag set; no scientific measurement had begun in either; no accepted job duplicated).",
  "artifacts": [
    {"path": "run_002_igdesign_codesign/inputs/ev0_gate_result.json", "sha256": sha(R/"run_002_igdesign_codesign/inputs/ev0_gate_result.json")},
    {"path": "run_002_igdesign_codesign/raw/ev0_reference_records/boltz_run_attempt3/boltz_results_reference_trimer/predictions/reference_trimer/reference_trimer_model_0.pdb", "sha256": sha(R/"run_002_igdesign_codesign/raw/ev0_reference_records/boltz_run_attempt3/boltz_results_reference_trimer/predictions/reference_trimer/reference_trimer_model_0.pdb")},
    {"path": "run_002_igdesign_codesign/raw/ev0_reference_records/boltz_run_attempt3/boltz_results_reference_trimer/predictions/reference_trimer/confidence_reference_trimer_model_0.json", "sha256": sha(R/"run_002_igdesign_codesign/raw/ev0_reference_records/boltz_run_attempt3/boltz_results_reference_trimer/predictions/reference_trimer/confidence_reference_trimer_model_0.json")},
    {"path": "run_002_igdesign_codesign/raw/ev0_reference_records/reference_trimer.yaml", "sha256": sha(R/"run_002_igdesign_codesign/raw/ev0_reference_records/reference_trimer.yaml")},
    {"path": "run_002_igdesign_codesign/raw/ev0_reference_records/attempt_1_invalid_fasta/failure_record.json", "sha256": sha(R/"run_002_igdesign_codesign/raw/ev0_reference_records/attempt_1_invalid_fasta/failure_record.json")},
    {"path": "run_002_igdesign_codesign/raw/ev0_reference_records/attempt_2_missing_msa/failure_record.json", "sha256": sha(R/"run_002_igdesign_codesign/raw/ev0_reference_records/attempt_2_missing_msa/failure_record.json")},
    {"path": "run_002_igdesign_codesign/code/s3_ev0_gate.py", "sha256": sha(R/"run_002_igdesign_codesign/code/s3_ev0_gate.py")}
  ],
  "endpoints": []
}
json.dump(ev, open(R/"S3_evidence.json","w"), indent=2)
print("S3 evidence written")
