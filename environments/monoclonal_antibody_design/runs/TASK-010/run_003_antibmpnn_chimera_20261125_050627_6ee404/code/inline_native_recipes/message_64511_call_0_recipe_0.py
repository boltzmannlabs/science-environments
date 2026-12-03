from sci_tools import terminal
import json
NR="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/single_target_4g6j_20261126T072534Z"
LED=f"python3 /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py --root {NR}"
plan=json.load(open(f"{NR}/plan_single_target_v1.json"))
st2=[s for s in plan['stages'] if s['id']=='ST2_freeze_rank'][0]
v=json.loads(json.dumps(st2));v['id']='ST2_freeze_rank_v2'
v['parameters']={'task':'prospective rank by frozen intrinsic rule and hash-freeze candidate set (interface repair: undefined variable fixed)','outputs':['runs/freeze/frozen_shortlist_v2.json','runs/freeze/independence_test_v2.json']}
v['outputs']=[{"path":"runs/freeze/frozen_shortlist_v2.json","role":"frozen_shortlist"},{"path":"runs/freeze/independence_test_v2.json","role":"independence_test"}]
json.dump(v,open(f"{NR}/plan_st2_v2.json","w"),indent=2)
# patch ST2 script output paths
sp=f"{NR}/code/ST2_freeze.py";s=open(sp).read().replace("frozen_shortlist.json","frozen_shortlist_v2.json").replace("independence_test.json","independence_test_v2.json");open(sp,'w').write(s)
# validate ST5 first
import hashlib
def sha(p):return hashlib.sha256(open(p,'rb').read()).hexdigest()
p=f"{NR}/work/findings_disposition_v2.json"
ev5={"stage":"ST5_findings_v2","outcome":"success","summary":"All 67 research findings registered with dispositions via supported ledger decide.",
     "artifacts":[{"path":p,"sha256":sha(p)}],"endpoints":[]}
json.dump(ev5,open(f"{NR}/work/st5_evidence.json","w"),indent=2)
r=terminal(f"{LED} validate --stage ST5_findings_v2 --evidence {NR}/work/st5_evidence.json 2>&1",timeout=30);print("ST5:",r["output"][:300])
r=terminal(f"{LED} replace-stage --stage ST2_freeze_rank --file {NR}/plan_st2_v2.json --reason 'Interface failure: undefined variable in independence-test code; corrected, same scientific operation, versioned output paths.' 2>&1",timeout=30);print("replace ST2:",r["output"][:300])
