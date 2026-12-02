import json
D="/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_13_18_20261128T051639Z/repair_20261128T134526Z/task13"
RUN="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_013_c5_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
env=json.load(open(D+"/actual-native-return.json"))
canon=json.loads(env["summary"])
local=json.load(open(RUN+"/research/antigen_researcher_leaf.json"))
print("canonical top keys:",list(canon.keys()))
print("local top keys:",list(local.keys()))
print("canonical run_id:",canon.get("run_id"),"native_run_id:",canon.get("native_run_id"))
print("local run_id:",local.get("run_id"),"native_run_id:",local.get("native_run_id"))
# field-level diff per finding
cf={f['finding_id']:f for f in canon['findings']}
lf={f['finding_id']:f for f in local['findings']}
print("canonical findings:",len(cf),"local findings:",len(lf))
for fid in cf:
    c,l=cf[fid],lf.get(fid,{})
    diffs=[k for k in set(c)|set(l) if c.get(k)!=l.get(k)]
    if diffs: print(fid,"DIFF FIELDS:",diffs)
    if fid in ('antigen.004','antigen.006','antigen.010'):
        print("  canon owner/severity/next:",c.get('owner'),c.get('severity'),repr(c.get('next_action'))[:60])
        print("  local owner/severity/next:",l.get('owner'),l.get('severity'),repr(l.get('next_action'))[:60])
