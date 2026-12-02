from sci_tools import terminal
import json
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design"
p=f"{ROOT}/research/benchmark/benchmark_analyst_research_001.json"
d=json.load(open(p))
print("keys:",list(d.keys()))
print("schema:",d.get("schema_version"),"task:",d.get("task_id"))
print("worker:",d.get("worker"),"phase:",d.get("phase"),"run_id:",d.get("run_id"),"native_run_id:",d.get("native_run_id"))
print("status:",d.get("status"),"exec:",d.get("scientific_execution_performed"))
print("n findings:",len(d.get("findings",[])))
