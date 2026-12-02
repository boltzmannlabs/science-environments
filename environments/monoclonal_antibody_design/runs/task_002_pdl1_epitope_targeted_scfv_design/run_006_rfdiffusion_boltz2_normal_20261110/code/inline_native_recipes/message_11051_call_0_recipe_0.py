from pathlib import Path
import hashlib,json
root=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design')
run=root/'results/task_002_pdl1_epitope_targeted_scfv_design/20261110_rf_antibody_boltz2'
bench=run/'evidence/benchmark_20261111_open_source'
files=[run/'evidence/benchmark_comparison.md',bench/'workflow.md',bench/'reference_metrics/reference_metrics.json',bench/'prodigy/reference.md',bench/'freesasa/reference.md',bench/'dockq/reference.md',bench/'foldseek/reference.md',bench/'boltz2/reference.md',bench/'abnumber/reference.md',bench/'candidate_metrics.csv',bench/'open_source_benchmark.json']
for p in files:
 h=hashlib.sha256(p.read_bytes()).hexdigest()
 print(p.relative_to(root), h, p.stat().st_size)
