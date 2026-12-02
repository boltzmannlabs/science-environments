from pathlib import Path
import csv,json
base=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_004_lcat_reference_fab_cdrh3_reconstruction/20261111_lcat_cdrh3_multworkflow')
rows={r['candidate_id']:r for r in csv.DictReader((base/'candidates.csv').open())}
print({k:{x:rows[k].get(x) for x in ['AAR','CAAR','CDR_H3_CA_RMSD_A','TMscore','lDDT','DockQ']} for k in ['task004_sample1','task004_sample6','task004_sample9']})
print(json.loads((base/'evidence/current_candidates_structural_lddt_tm.json').read_text()))
print(json.loads((base/'evidence/current_candidates_cdrh3_dockq.json').read_text()))