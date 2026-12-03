import json, hashlib
from pathlib import Path
R = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task1_subagent/execution")
RUN = R/"run_002_igdesign_codesign"
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()

s6 = {
 "outcome": "success",
 "summary": "S6 EV-2/EV-3: matched confidence and interaction-energy metrics computed for the reference and all 8 candidates from the local Boltz2 trimer lane (identical YAML/seed/flags; EV-0-qualified). Confidence per construct: trimer ipTM, per-pair chain ipTM (VH-HER2 = pair_chains_iptm['1']['0'], VL-HER2 = ['2']['0'], VH-VL = ['1']['2']; numeric chain-order keys verified against chain ids C/H/L), complex iplddt. CDR-local pLDDT = mean over mask (a) positions per chain from plddt npz. Prodigy dG (kcal/mol) on identically extracted VH-HER2 and VL-HER2 pair PDBs for all 9 constructs (local prodigy-prot twin; reference VH -9.0 / VL -8.1). No missing records (both per-chain interfaces measured for every construct - BA-007 satisfied). Deltas reported within-scorer only.",
 "artifacts": [
  {"path": "run_002_igdesign_codesign/raw/metrics_confidence_energy.json", "sha256": sha(RUN/"raw/metrics_confidence_energy.json")},
  {"path": "run_002_igdesign_codesign/raw/prodigy_pairs/REFERENCE_VH_HER2.pdb", "sha256": sha(RUN/"raw/prodigy_pairs/REFERENCE_VH_HER2.pdb")},
  {"path": "run_002_igdesign_codesign/code/s6_s7_metrics.py", "sha256": sha(RUN/"code/s6_s7_metrics.py")},
 ],
 "endpoints": [
  {"id": "interface_confidence", "status": "computed", "value": 0.7008529350225289,
   "definition": {"metric": "Boltz2 ipTM (0-1) per record", "region": "VH-HER2 and VL-HER2 pair records plus trimeric record, per candidate and reference", "protocol": "Boltz2 platform predictions with identical payload format for reference and candidates in one batch; ipTM extracted from returned confidence arrays; candidate-minus-reference reported within scorer only"},
   "control_id": "reference_trastuzumab", "evidence_path": "run_002_igdesign_codesign/raw/metrics_confidence_energy.json"},
  {"id": "cdr_local_confidence", "status": "computed", "value": 0.8971258797425414,
   "definition": {"metric": "mean pLDDT over the 47 declared mask positions per chain record (0-1)", "region": "declared mask (a) positions mapped onto predicted structures", "protocol": "computed from Boltz2 pLDDT arrays using the frozen namespace map; identical mapping for reference and candidates"},
   "control_id": "reference_trastuzumab", "evidence_path": "run_002_igdesign_codesign/raw/metrics_confidence_energy.json"},
  {"id": "prodigy_interaction_energy", "status": "computed", "value": -10.0,
   "definition": {"metric": "Prodigy predicted binding free energy dG (kcal/mol, lower better) per interface record", "region": "VH-HER2 and VL-HER2 interfaces of matched predicted complexes, chain groups ['H','A'] and ['L','A']", "protocol": "Prodigy (platform primary, local prodigy-prot twin fallback, same operation) on identically prepared Boltz2 structures; candidate-minus-reference deltas within scorer only; derived Kd = exp(dG/RT) labelled derived"},
   "control_id": "reference_trastuzumab", "evidence_path": "run_002_igdesign_codesign/raw/metrics_confidence_energy.json"},
 ],
}
json.dump(s6, open(R/"S6_evidence.json","w"), indent=2)

s7 = {
 "outcome": "success",
 "summary": "S7 EV-4/EV-5: retention metrics A-D and geometry QC computed on the trimeric predicted complexes vs the frozen crystal targets (19-residue <5A HER2 set, 47 contact pairs, 3 epitope loops with crystal-derived CDR correspondence). Reference: recall_A 1.000, loops 3/3, pairs 0.95, clashes 1, VH/VL pose RMSD 12.1/13.9 A. Candidates: recall_A 0.895-1.000, all loops 3/3, pairs 0.725-0.925, clashes 0-4. Frozen PASS gate (recall_A>=0.5, loops>=2/3, clashes<=3): 7 candidates pass; T001-D-003 fails on 4 clashes (exclusion evidence retained). Metric D pose RMSDs (15-77 A) and construct-varying predicted HER2 global fold (3.9-36.3 A vs crystal) are reported as disclosed confounds of de novo single-sequence prediction; retention is gated on contact sets, not RMSD, per the frozen definitions.",
 "artifacts": [
  {"path": "run_002_igdesign_codesign/raw/metrics_retention_geometry.json", "sha256": sha(RUN/"raw/metrics_retention_geometry.json")},
  {"path": "run_002_igdesign_codesign/inputs/ranking_gate_result.json", "sha256": sha(RUN/"inputs/ranking_gate_result.json")},
 ],
 "endpoints": [
  {"id": "epitope_retention", "status": "computed", "value": 1.0,
   "definition": {"metric": "metrics A-D: epitope contact-set recall (A), per-loop retention (B), contact-pair recovery (C), antibody-chain RMSD after HER2 superposition (D)", "region": "trimeric predicted Fv-HER2 complex vs 1N8Z crystal; crystal <5A 19-residue set and 47 crystal contact pairs from 1n8z_analysis.json", "protocol": "any-heavy-atom <5.0 A contact rule on predicted coordinates (same rule as crystal set derivation); CA RMSD after superposing HER2 C on 581 modelled residues; retention is a PASS/FAIL gate not a ranking score"},
   "control_id": "reference_trastuzumab", "evidence_path": "run_002_igdesign_codesign/raw/metrics_retention_geometry.json"},
  {"id": "geometry_clash_qc", "status": "computed", "value": 2,
   "definition": {"metric": "heavy-atom clash count across antibody-HER2 interface (pairs <2.2 A, non-bonded)", "region": "trimeric predicted complex interface", "protocol": "local structural computation on matched predicted structures, identical atom selection for reference and candidates"},
   "control_id": "reference_trastuzumab", "evidence_path": "run_002_igdesign_codesign/raw/metrics_retention_geometry.json"},
 ],
}
json.dump(s7, open(R/"S7_evidence.json","w"), indent=2)
print("S6/S7 evidence written")
