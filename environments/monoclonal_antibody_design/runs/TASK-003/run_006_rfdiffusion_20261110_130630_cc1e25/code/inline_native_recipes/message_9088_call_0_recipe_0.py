from pathlib import Path
import csv
base=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design')
# normalize task4 benchmark widths by padding missing trailing fields
p=base/'results/task_004_lcat_reference_fab_cdrh3_reconstruction/20261111_lcat_cdrh3_multworkflow/benchmark_comparison.csv'
rows=list(csv.reader(p.open())); n=len(rows[0]); rows=[r+['']*(n-len(r)) for r in rows]
with p.open('w',newline='') as f: csv.writer(f).writerows(rows)
# task5 candidate structure paths
p=base/'results/task_005_gal3bp_glycan_aware_interface_refinement/20261110_cdrh3_boltz2_glycan_prodigy/candidates.csv'
rows=list(csv.DictReader(p.open()))
for r in rows:
 cid=r['candidate_id']
 if cid.startswith('cand'):
  r['structure_file']=f'structures/task005_{cid}_complex.pdb'
with p.open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=rows[0].keys()); w.writeheader(); w.writerows(rows)
print('fixed task4 CSV widths and task5 structure paths')