import json, hashlib
from pathlib import Path
ORIG=Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
REC=ORIG/"benchmark_recovery_20261126T050919Z"; RUN=REC/'run_001_antibmpnn_interface_refinement'
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
files=['run_001_antibmpnn_interface_refinement/designed_sequences.fasta','run_001_antibmpnn_interface_refinement/metrics.json',
 'run_001_antibmpnn_interface_refinement/shortlist.csv','run_001_antibmpnn_interface_refinement/benchmark_comparison.csv',
 'run_001_antibmpnn_interface_refinement/report.md','run_001_antibmpnn_interface_refinement/results/oasis_humanness.xlsx',
 'run_001_antibmpnn_interface_refinement/results/oasis_receipt.json','run_001_antibmpnn_interface_refinement/results/humanness_panel.csv',
 'run_001_antibmpnn_interface_refinement/results/comparability_labels.json','run_001_antibmpnn_interface_refinement/results/interpretation.json',
 'run_001_antibmpnn_interface_refinement/inputs/prep_gate.json','run_001_antibmpnn_interface_refinement/inputs/frozen_panel.json',
 'native_returns/manifest.json','research/recovery_plan_v2.json']
manifest={'record':'post_validation_review_manifest','created':'2026-11-26','task_id':'task_005_gal3bp_glycan_aware_interface_refinement',
 'recovery_root':str(REC),'run':'run_001_antibmpnn_interface_refinement',
 'ledger_plan_sha256':'ba57f5b5a08b2893bf26def46d8551879953b2dc7e7874c360897d1a6786e85a',
 'artifacts':{f:sha(REC/f) for f in files},
 'scope':['BM05-01/02 matched paired-chain humanness on frozen 7-arm panel','BM05-03 paper-Mut1 geometry comparability label','BM05-04 MD/glycan comparability labels','preservation of prior validated science','source-reported vs executed separation'],
 'claim_boundaries':['OASis percentile is sequence-population descriptor, not immunogenicity','paper reproduction NOT achieved; study coords unavailable','germline identity not humanness','E2 out of scope','no MD/SASA/generation rerun']}
p=REC/'results/review_manifest.json'; p.write_text(json.dumps(manifest,indent=1))
print("manifest written:",p,"sha",sha(p)[:16])
for f in files[:5]: print(" ",f,sha(REC/f)[:12])