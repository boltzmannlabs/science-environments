from pathlib import Path
q=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_004_lcat_reference_fab_cdrh3_reconstruction/20261111_lcat_cdrh3_multworkflow')
for fn in ['report.md','evidence/original_summary.md']:
 print('\n---',fn)
 for i,line in enumerate((q/fn).read_text().splitlines(),1):
  if 'results/' in line or 'structures/' in line or 'evidence/' in line: print(i,line)
