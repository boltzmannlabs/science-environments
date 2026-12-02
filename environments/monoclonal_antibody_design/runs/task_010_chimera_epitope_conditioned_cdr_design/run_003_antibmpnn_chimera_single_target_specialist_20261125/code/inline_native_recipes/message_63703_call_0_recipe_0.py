from sci_tools import terminal
import json, hashlib
RR="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/benchmark_recovery_20261126T050919Z"
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
p=f"{RR}/work/recovery_result_review/evidence_reviewer_record_schema_valid.json"
print("record sha:",sha(p),"match:",sha(p)=="8d39a8fa3facd217327940a55bc1ca35b30c72bbcd36e4c8cc0288eee8e3f07e")
d=json.load(open(p))
print("native_run_id:",d.get("native_run_id"),"phase:",d.get("phase"),"verdict:",d.get("verdict"),"findings:",len(d.get("findings",[])))
# controller closure check
r=terminal(f"/home/boltzmann10/anaconda3/bin/python {RR}/work/check_recovery_closure.py 2>&1",timeout=60)
print(r["output"][:2000])
