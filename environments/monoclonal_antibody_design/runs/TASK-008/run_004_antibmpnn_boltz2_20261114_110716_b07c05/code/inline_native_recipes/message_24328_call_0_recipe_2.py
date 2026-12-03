import csv, hashlib, os
TASK='task_008_egfr_scfv_design'
def sha(p):
    h=hashlib.sha256()
    with open(p,'rb') as f:
        for b in iter(lambda:f.read(1<<20),b''): h.update(b)
    return h.hexdigest()
def inv(root):
    out=[]
    for dp,_,fns in os.walk(root):
        for fn in fns:
            p=os.path.join(dp,fn); out.append((os.path.relpath(p,'.'),sha(p),os.path.getsize(p)))
    return sorted(out)
for run in ('run_001','run_002','run_003'):
    SRC=f'src/{TASK}/{run}'; RES=f'results/{TASK}/{run}'
    sa=f'{SRC}/inputs/saved_artifacts.csv'; rf=f'{SRC}/inputs/execution_records/run_files.csv'
    with open(sa,'w',newline='') as f:
        w=csv.writer(f); w.writerow(['path_relative_to_env','sha256','bytes'])
        for r in inv(SRC):
            if r[0]!=os.path.relpath(sa,'.'): w.writerow(r)
    with open(rf,'w',newline='') as f:
        w=csv.writer(f); w.writerow(['path_relative_to_env','sha256','bytes'])
        for r in inv(SRC)+inv(RES):
            if r[0]!=os.path.relpath(rf,'.'): w.writerow(r)
    print(run,'inventories refreshed (self-rows excluded)')
