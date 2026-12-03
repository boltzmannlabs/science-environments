from pathlib import Path
root=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_004_lcat_reference_fab_cdrh3_reconstruction/20261111_lcat_cdrh3_multworkflow/evidence/raw/abflow_benchmark_setup/datasets')
for p in sorted(root.rglob('*')):
 if p.is_file(): print(p.relative_to(root),p.stat().st_size)
