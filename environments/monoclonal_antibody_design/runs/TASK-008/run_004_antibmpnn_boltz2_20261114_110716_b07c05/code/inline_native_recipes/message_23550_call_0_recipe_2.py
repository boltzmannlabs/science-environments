import csv, hashlib, json, os
ENV='/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design'
T='task_008_egfr_scfv_design'
SRC=f'{ENV}/src/{T}/run_002'; RES=f'{ENV}/results/{T}/run_002'
tdp=f'{SRC}/inputs/execution_records/tool_details.json'
td=json.load(open(tdp))
td['C02']['polling']={
 'reader1':{'pid':1439398,'window':'2026-11-16T13:29:10Z..19:31:09Z','exit_reason':'local 6h watchdog cap (HARD_CAP_S); NOT a remote failure','last_poll':'19:29:09Z HTTP 404 = outcome_unknown','evidence':'inputs/execution_records/polling/reader1_20261116T1329-1931/'},
 'reader2':{'pid':2322585,'started':'2026-11-16T19:37:04Z','interval_s':120,'cap':'6h (renewal point ~2026-11-17T01:37Z)','first_poll':'19:37:08Z HTTP 404 = outcome_unknown','contract':'GET /api/result {docId, job_name} (unchanged)'}}
td['C02']['outcome']='pending_remote: no output as of 2026-11-16T19:37Z (continuous 404 = NoOutputFound = outcome_unknown); polling-only readers renewed at cap; never resubmitted'
json.dump(td,open(tdp,'w'),indent=2)
def sha(p):
    h=hashlib.sha256()
    with open(p,'rb') as f:
        for b in iter(lambda:f.read(1<<20),b''): h.update(b)
    return h.hexdigest()
def inv(root):
    out=[]
    for dp,_,fns in os.walk(root):
        for fn in fns:
            p=os.path.join(dp,fn); out.append((os.path.relpath(p,ENV),sha(p),os.path.getsize(p)))
    return sorted(out)
with open(f'{SRC}/inputs/saved_artifacts.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['path_relative_to_env','sha256','bytes'])
    for r in inv(SRC): w.writerow(r)
with open(f'{SRC}/inputs/execution_records/run_files.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['path_relative_to_env','sha256','bytes'])
    for r in inv(SRC)+inv(RES): w.writerow(r)
print('tool_details + inventories refreshed')
