from sci_tools import terminal
import json, hashlib
NR="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/single_target_4g6j_20261126T072534Z"
def sha(p):return hashlib.sha256(open(p,'rb').read()).hexdigest()
p=f"{NR}/work/post_validation_review/evidence_reviewer_record.json"
print("record sha:",sha(p)[:16],"match:",sha(p)=="85f6f656d3d1a5f90b132fbe9dd5bcc596392550e5a7f3e2db273649da4d8150")
d=json.load(open(p))
print("phase",d.get("phase"),"verdict",d.get("verdict"),"n findings",len(d.get("findings",[])),"n blockers",len(d.get("blockers",[])))
print("\n=== independence_test_v2.json ===")
it=json.load(open(f"{NR}/runs/freeze/independence_test_v2.json"))
print(json.dumps(it,indent=2)[:1200])
