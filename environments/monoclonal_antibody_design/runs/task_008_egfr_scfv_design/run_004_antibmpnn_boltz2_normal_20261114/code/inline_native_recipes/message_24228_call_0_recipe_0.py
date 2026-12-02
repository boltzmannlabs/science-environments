import csv, hashlib, json, os
# 1) wording gone?
bad=['8 seeds','8 distinct seeds','model geometry defect','absent a fixed tool version']
hits=[]
for p in ['results/task_008_egfr_scfv_design/run_002/report.md','results/task_008_egfr_scfv_design/run_002/run.json',
          'src/task_008_egfr_scfv_design/run_002/inputs/execution_records/tool_details.json',
          'benchmark/monoclonal_antibody_design/task_008_egfr_scfv_design/comparison.md',
          'src/task_008_egfr_scfv_design/run_002/logs/execution_summary.md']:
    t=open(p).read()
    for b in bad:
        if b in t: hits.append((p,b))
print('bad-wording hits:',hits or 'NONE')
# 2) canonical ID everywhere
import re
for p in ['results/task_008_egfr_scfv_design/run_002/run.json','benchmark/monoclonal_antibody_design/task_008_egfr_scfv_design/comparison.md']:
    t=open(p).read()
    ids=set(re.findall(r'6afb04[a-f0-9]{20}',t))
    print(p,'->',ids)
# 3) config hash chain intact
h=hashlib.sha256(open('configs/task_008_egfr_scfv_design/run_002.json','rb').read()).hexdigest()
y=open('src/task_008_egfr_scfv_design/run_002/run.yaml').read()
print('config sha256 match:', h in y, h[:16])
# 4) figures exactly 2 + names
figs=sorted(os.listdir('benchmark/monoclonal_antibody_design/task_008_egfr_scfv_design/figures'))
print('figures:',figs)
# 5) logs exactly 2 per run
for r in ('run_001','run_002','run_003'):
    ls=sorted(os.listdir(f'src/task_008_egfr_scfv_design/{r}/logs'))
    print(r,'logs:',ls)
# 6) config 5-key check
cfg=json.load(open('configs/task_008_egfr_scfv_design/run_002.json'))
print('config keys:',sorted(cfg.keys()))
# 7) refresh run_002 inventories (report/run.json/tool_details/logs/figures changed)
def sha(p):
    hh=hashlib.sha256()
    with open(p,'rb') as f:
        for b in iter(lambda:f.read(1<<20),b''): hh.update(b)
    return hh.hexdigest()
def inv(root):
    out=[]
    for dp,_,fns in os.walk(root):
        for fn in fns:
            p=os.path.join(dp,fn); out.append((os.path.relpath(p,'.'),sha(p),os.path.getsize(p)))
    return sorted(out)
SRC='src/task_008_egfr_scfv_design/run_002'; RES='results/task_008_egfr_scfv_design/run_002'
with open(f'{SRC}/inputs/saved_artifacts.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['path_relative_to_env','sha256','bytes'])
    for r in inv(SRC): w.writerow(r)
with open(f'{SRC}/inputs/execution_records/run_files.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['path_relative_to_env','sha256','bytes'])
    for r in inv(SRC)+inv(RES): w.writerow(r)
print('inventories refreshed')
