from sci_tools import terminal
import json, hashlib
RR="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/benchmark_recovery_20261126T050919Z"
p=f"{RR}/work/recovery_result_review/evidence_reviewer_record.json"
d=json.load(open(p))
print("keys:",list(d.keys()))
print("findings:",len(d.get("findings",[])))
for f in d.get("findings",[])[:10]:
    print(" ",f.get("finding_id"),f.get("severity"),str(f.get("claim",""))[:100])
