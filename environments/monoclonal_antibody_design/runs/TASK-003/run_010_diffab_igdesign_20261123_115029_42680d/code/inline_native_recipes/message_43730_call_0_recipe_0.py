import csv, json, shutil, os
from pathlib import Path
ROOT = Path('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task3_subagent/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison')
ENV = Path('/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design')
TID = 'task_003_pd1_framework_guided_cdr_design'; RID = 'run_004_diffab_igdesign_comparison'
R = ENV/'results'/TID/RID
iface = {r['candidate_id']: r for r in csv.DictReader(open(ROOT/'runs/EVAL/ev_iface.csv'))}
sl_ids = [r['candidate_id'] for r in csv.DictReader(open(R/'shortlist.csv'))] + ['comparator_H965','comparator_D12']
n = 0
for cid in sl_ids:
    rel = iface[cid]['best_pose']  # relative to runs/EVAL
    src = ROOT/'runs/EVAL'/rel
    if src.exists():
        dst = R/'structures'/f'{cid}_best_pose.cif'
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(src, dst); n += 1
    else:
        print('MISSING', cid, rel)
print('structures copied:', n)
# also fix saved_artifacts.csv and run_files.csv now that results exist
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
import csv as _csv
arts = [{'path': str(p.relative_to(ENV)), 'role': 'result', 'bytes': p.stat().st_size, 'sha256': sha(p)}
        for p in sorted(R.rglob('*')) if p.is_file()]
with open(ENV/'src'/TID/RID/'inputs'/'saved_artifacts.csv','w',newline='') as f:
    w = _csv.DictWriter(f, fieldnames=['path','role','bytes','sha256']); w.writeheader(); w.writerows(arts)
files = [{'path': str(p.relative_to(ENV)), 'bytes': p.stat().st_size, 'sha256': sha(p)}
         for base in [ENV/'src'/TID/RID, R] for p in sorted(base.rglob('*')) if p.is_file()]
with open(ENV/'src'/TID/RID/'inputs'/'execution_records'/'run_files.csv','w',newline='') as f:
    w = _csv.DictWriter(f, fieldnames=['path','bytes','sha256']); w.writeheader(); w.writerows(files)
print('inventories updated: artifacts', len(arts), 'files', len(files))