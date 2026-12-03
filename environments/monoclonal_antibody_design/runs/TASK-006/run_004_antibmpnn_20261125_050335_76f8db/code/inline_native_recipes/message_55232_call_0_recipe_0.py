from sci_tools import write_file
import json, hashlib
from pathlib import Path

root = Path("/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design")
run = root / "run_001_ppiflow_antibmpnn_boltz2"

def art(rel, role=""):
    p = root / rel
    if not p.is_file():
        raise FileNotFoundError(rel)
    d = {"path": rel, "sha256": hashlib.sha256(p.read_bytes()).hexdigest()}
    if role: d["role"] = role
    return d

plan = {
  "workflows": [
    {"id": "wfA_ppiflow_codesign", "objective": "Antigen-conditioned CDR backbone+sequence codesign (PPIFlow): epitope-conditioned VHH candidates with CDR3 5-13 on the fixed 3EAK-A framework; evaluated on the four properties."},
    {"id": "wfB_antibmpnn_frozen_backbone", "objective": "Frozen-backbone CDR sequence redesign (AntiBMPNN): strictest fixed-framework interpretation; evaluated on the four properties under the matched protocol."},
    {"id": "evaluation_shared", "objective": "Matched-protocol evaluation of all valid candidates plus parent control: aggregation (A3D SAP + exposure KD), humanness (BioPhi OASis), interface energy (PRODIGY), cross-target specificity (two-point PRODIGY contrast)."}
  ],
  "endpoints": [
    {"id": "EP1_aggregation_propensity",
     "definition": "Spatial surface aggregation propensity: Aggrescan3D 2.0 standalone folded-state per-residue SAP mean (native A3D scale, lower better); secondary exposure-filtered Kyte-Doolittle mean over residues with Shrake-Rupley relative exposure >0.3; no cross-method cutoff; parent 3EAK control on both scales.",
     "control_id": "parent_3eakA"},
    {"id": "EP2_humanness",
     "definition": "BioPhi 1.0.11 OASis Identity (Kabat numbering, relaxed prevalence >=10% of OAS subjects, OASis_9mers_v1.db md5 28fa18135b3ef1710970f72b5953cbc5; 0-1 scale, higher better); parent 3EAK control under the same snapshot.",
     "control_id": "parent_3eakA"},
    {"id": "EP3_interface_interaction_energy",
     "definition": "PRODIGY 2.2.4 predicted binding affinity (kcal/mol; more negative favorable), partner selection A/B (HA) or A/T (RSV), bound-minus-separated energy definition under one protocol; parent 3EAK on the same poses.",
     "control_id": "parent_3eakA"},
    {"id": "EP4_cross_target_specificity",
     "definition": "Per-candidate two-point PRODIGY contrast D = dG(decoy) - dG(intended) (positive favors intended): HA candidates vs RSV 7LUC A+B+C and RSV candidates vs HA 5VLI A+B; no-contact decoys undefined (never zero); parent under both panels.",
     "control_id": "parent_3eakA"}
  ],
  "stages": []
}

# Candidate extraction stage (manual, no command needed)
s1 = {
  "id": "S_candidate_validity", "workflow": "evaluation_shared", "kind": "manual",
  "operation": "candidate extraction and CDR-only/framework validity checks",
  "tool": "Biopython 1.84", "version": "1.84",
  "parameters": {"framework_residues": 95, "cdr_spans": [[26,35],[55,60],[102,117]],
                 "tolerance_A": 0.5, "loop_lengths": [7,6,"5-13"]},
  "inputs": [art("run_001_ppiflow_antibmpnn_boltz2/shared/prep/position_map.json", "position_map"),
             art("run_001_ppiflow_antibmpnn_boltz2/wfB/antibmpnn_platform/extracted/antibmpnn_results.csv", "antibmpnn_results")],
  "depends_on": [],
  "outputs": [art("run_001_ppiflow_antibmpnn_boltz2/evaluation/candidates/candidate_table.json", "candidate_table")],
  "required_endpoints": [],
}
plan["stages"].append(s1)

# A3D/KD aggregation
s2 = {
  "id": "S_aggregation", "workflow": "evaluation_shared", "kind": "manual",
  "operation": "aggregation: Aggrescan3D SAP + exposure-filtered Kyte-Doolittle",
  "tool": "Aggrescan3D 2.0 standalone + Biopython ShrakeRupley", "version": "2.0 / 1.84",
  "parameters": {"sasa_exposure_threshold": 0.3, "scale": "A3D native + KD"},
  "inputs": [art("run_001_ppiflow_antibmpnn_boltz2/evaluation/candidates/candidate_table.json", "candidates")],
  "depends_on": ["S_candidate_validity"],
  "outputs": [art("run_001_ppiflow_antibmpnn_boltz2/evaluation/native/aggregation_results.csv", "aggregation_results")],
  "required_endpoints": ["EP1_aggregation_propensity"],
}
plan["stages"].append(s2)

# Humanness
s3 = {
  "id": "S_humanness", "workflow": "evaluation_shared", "kind": "manual",
  "operation": "humanness: BioPhi OASis Identity",
  "tool": "BioPhi 1.0.11 OASis", "version": "1.0.11",
  "parameters": {"scheme": "kabat", "min_percent_subjects": 10, "db_md5": "28fa18135b3ef1710970f72b5953cbc5"},
  "inputs": [art("run_001_ppiflow_antibmpnn_boltz2/evaluation/candidates/all_candidate_sequences.fasta", "fasta")],
  "depends_on": ["S_candidate_validity"],
  "outputs": [art("run_001_ppiflow_antibmpnn_boltz2/evaluation/native/humanness/humanness_results.csv", "humanness_results")],
  "required_endpoints": ["EP2_humanness"],
}
plan["stages"].append(s3)

# PRODIGY energies + specificity
s4 = {
  "id": "S_interface_specificity", "workflow": "evaluation_shared", "kind": "manual",
  "operation": "interface energy and two-point cross-target specificity",
  "tool": "PRODIGY 2.2.4 (prodigy_prot)", "version": "2.2.4",
  "parameters": {"partner_selection": "A/B (HA), A/T (RSV)", "units": "kcal/mol",
                 "contrast": "D = dG(decoy) - dG(intended)"},
  "inputs": [art("run_001_ppiflow_antibmpnn_boltz2/evaluation/candidates/complex_manifest.json", "complex_manifest")],
  "depends_on": ["S_candidate_validity"],
  "outputs": [art("run_001_ppiflow_antibmpnn_boltz2/evaluation/native/prodigy_results.csv", "prodigy_results")],
  "required_endpoints": ["EP3_interface_interaction_energy", "EP4_cross_target_specificity"],
}
plan["stages"].append(s4)

# Bundle assembly (outputs are all bundle files incl report)
bundle_files = ["designed_sequences.fasta","property_predictions.csv","specificity_predictions.csv","metrics.json","shortlist.csv","report.md"]
s5 = {
  "id": "S_bundle", "workflow": "evaluation_shared", "kind": "manual",
  "operation": "bundle assembly with predeclared selection rule",
  "tool": "local postprocess", "version": "1.0",
  "parameters": {"selection_rule_sha256": hashlib.sha256((run/"evaluation/selection_rule.json").read_bytes()).hexdigest()},
  "inputs": [art("run_001_ppiflow_antibmpnn_boltz2/evaluation/native/aggregation_results.csv", "agg"),
             art("run_001_ppiflow_antibmpnn_boltz2/evaluation/native/humanness/humanness_results.csv", "hum"),
             art("run_001_ppiflow_antibmpnn_boltz2/evaluation/native/prodigy_results.csv", "pro"),
             art("run_001_ppiflow_antibmpnn_boltz2/evaluation/selection_rule.json", "rule")],
  "depends_on": ["S_aggregation","S_humanness","S_interface_specificity"],
  "outputs": [art(f"run_001_ppiflow_antibmpnn_boltz2/bundle/{f}", f) for f in bundle_files],
  "required_endpoints": [],
}
plan["stages"].append(s5)

path = root/".execution/plan_full.json"
path.write_text(json.dumps(plan,indent=2))
print("plan stages:",len(plan["stages"]),"endpoints:",len(plan["endpoints"]))
print("written",path)
