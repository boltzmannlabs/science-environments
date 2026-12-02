from pathlib import Path
import shutil, csv, json, hashlib, os
base=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design')
# task5 legacy relocation
src=base/'results/task_005_gal3bp_glycan_aware_interface_refinement/evidence/legacy_flat'
dst=base/'results/task_005_gal3bp_glycan_aware_interface_refinement/20261110_cdrh3_boltz2_glycan_prodigy/evidence/legacy_flat'
dst.parent.mkdir(parents=True,exist_ok=True)
if src.exists(): shutil.move(str(src),str(dst))
# task2 shortlist only shortlisted=yes
p=base/'results/task_002_pdl1_epitope_targeted_scfv_design/20261110_rf_antibody_boltz2/candidates.csv'
rows=list(csv.DictReader(p.open()))
short=[r for r in rows if str(r.get('shortlisted','')).lower()=='yes']
sp=p.parent/'shortlist.csv'
with sp.open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(short)
# task4 preserve all-candidate inventory if available, and use existing candidates as shortlist
p4=base/'results/task_004_lcat_reference_fab_cdrh3_reconstruction/20261111_lcat_cdrh3_multworkflow/candidates.csv'
all4=p4.parent/'evidence/all_candidates.csv'
if all4.exists() and sum(1 for _ in all4.open())>1:
    shutil.copy2(all4,p4.parent/'candidates_all_generated.csv')
# source cleanup: move duplicate root scripts into code/legacy_root, keep code dirs untouched
for task,names in {
 'task_004_lcat_reference_fab_cdrh3_reconstruction':['aar.py','prepare_struct.py','struct_metrics.py'],
 'task_005_gal3bp_glycan_aware_interface_refinement':['design_cdrh3.py','interface_metrics.py','prepare_struct.py']}.items():
    root=base/'src'/task; leg=root/'code/legacy_root'; leg.mkdir(parents=True,exist_ok=True)
    for n in names:
        p=root/n
        if p.exists(): shutil.move(str(p),str(leg/n))
# task2 source outputs already relocated; remove pycache noise where present
for p in base.rglob('__pycache__'):
    if any(x in str(p) for x in ['task_002','task_003','task_004','task_005']): shutil.rmtree(p)
print('secondary normalization complete')