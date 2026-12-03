from sci_tools import terminal
import json, hashlib
RR="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/benchmark_recovery_20261126T050919Z"
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
p=f"{RR}/work/recovery_result_review/evidence_reviewer_record.json"
print("record sha:",sha(p))
print("reported :","b5276edfe1be6b785431615f7161a1dee95829d619b099f62af70b812481c3b7")
print("MATCH:",sha(p)=="b5276edfe1be6b785431615f7161a1dee95829d619b099f62af70b812481c3b7")
# plan sha discrepancy check
print("frozen manifest plan_sha256:",json.load(open(f"{RR}/work/recovery_review_manifest.json"))["plan_sha256"])
print("on-disk plan sha:",sha(f"{RR}/plan_recovery_v1.json"))
LED=f"python3 /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py --root {RR}"
print("ledger plan sha:",json.loads(terminal(f"{LED} status",timeout=30)["output"])["plan_sha256"])
