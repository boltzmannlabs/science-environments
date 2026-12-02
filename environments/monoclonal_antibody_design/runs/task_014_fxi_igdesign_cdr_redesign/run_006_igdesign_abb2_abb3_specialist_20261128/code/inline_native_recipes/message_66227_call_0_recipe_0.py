from sci_tools import terminal, read_file
L="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
R="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
import json,hashlib,os
# inspect findings decisions requirements: need every finding decided. We'll decide in batches after plan import.
F={}
st=json.loads(terminal("python3 %s --root %s status"%(L,R))["output"])
print("findings count",len(st["findings"]))
for f in st["findings"]:
    F[f["id"]]=f
print("ids:", sorted(F.keys()))