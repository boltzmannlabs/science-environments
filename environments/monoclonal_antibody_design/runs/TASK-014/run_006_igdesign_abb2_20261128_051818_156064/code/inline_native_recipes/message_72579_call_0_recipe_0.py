from sci_tools import terminal
import json,os
N="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/alternatives_20261128T170632Z"
L="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
TASK="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/tasks/monoclonal_antibody_design/task_014_fxi_igdesign_cdr_redesign.md"
os.makedirs(N+"/.execution",exist_ok=True)
o=terminal("python3 %s --root %s init --task-id task_014_fxi_igdesign_cdr_redesign --task-file %s --required-output results/fxi_results/designed_sequences.fasta --required-output results/fxi_results/shortlist.csv --required-output results/fxi_results/metrics.json --required-output results/fxi_results/benchmark_comparison.csv --required-output results/fxi_results/report.md"%(L,N,TASK))
print("init",o["output"][:900])
# inspect one research record shape
rec=json.load(open(N+"/research/workflow_scientist_record.json"))
print("workflow record keys",list(rec.keys()))
print("findings count",len(rec.get("findings",[])))