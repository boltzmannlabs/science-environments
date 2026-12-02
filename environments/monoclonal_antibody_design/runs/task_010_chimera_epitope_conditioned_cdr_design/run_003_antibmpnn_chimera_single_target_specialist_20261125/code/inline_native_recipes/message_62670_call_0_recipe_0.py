from sci_tools import terminal
import json, hashlib
RR="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/benchmark_recovery_20261126T050919Z"
p=f"{RR}/criteria_freeze.json"
h=hashlib.sha256(open(p,'rb').read()).hexdigest()
print("criteria freeze sha256:", h)
# Record freeze in ledger events via a small supported op: we will include hash in plan inputs
# Import the 5 leaf records. Need to fix workflow_scientist native_run_id missing.
import glob
for f in sorted(glob.glob(f"{RR}/research_records/*.json")):
    d=json.load(open(f))
    print(f.split("/")[-1], "| worker:", d.get("worker"), "| phase:", d.get("phase"), "| native_run_id:", d.get("native_run_id"), "| run_id:", d.get("run_id"), "| schema:", d.get("schema_version"), "| exec:", d.get("scientific_execution_performed"))
