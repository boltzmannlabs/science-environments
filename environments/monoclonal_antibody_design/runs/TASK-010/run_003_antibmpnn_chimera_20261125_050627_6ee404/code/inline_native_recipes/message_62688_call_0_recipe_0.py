from sci_tools import terminal
import json, hashlib
RR="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/benchmark_recovery_20261126T050919Z"
src=f"{RR}/research_records/workflow_scientist_task10.json"
d=json.load(open(src))
d["worker"]="antibody-workflow-scientist-v2"
d["native_run_id"]="sa-0-eb664dab"
d["_transport_correction"]="worker label and native_run_id restored to approved specialist identity and real leaf run ID from native receipt sa-0-eb664dab; original record preserved unchanged"
dst=f"{RR}/research_records/workflow_scientist_task10_corrected.json"
json.dump(d,open(dst,'w'),indent=2)
print("corrected copy sha:",hashlib.sha256(open(dst,'rb').read()).hexdigest())
# Import all five returns
LED=f"python3 /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py --root {RR}"
files=["antigen_researcher_v2_task10.json","tool_scout_v2_task10.json","benchmark_analyst_task10.json","workflow_scientist_task10_corrected.json","evidence_reviewer_task10.json"]
for f in files:
    r=terminal(f"{LED} import-return --file {RR}/research_records/{f} 2>&1",timeout=30)
    print(f,"->",r["output"][:400])
