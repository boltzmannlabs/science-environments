from sci_tools import terminal, read_file
import os, json
R="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
L="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
TASK="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/tasks/monoclonal_antibody_design/task_014_fxi_igdesign_cdr_redesign.md"
for d in ["research","execution","review","code","inputs","inputs/execution_records","inputs/submitted_requests","logs","results","results/fxi_results","results/raw","results/structures"]:
    os.makedirs(os.path.join(R,d),exist_ok=True)
print(terminal("python3 %s --root %s init --task-id task_014_fxi_igdesign_cdr_redesign --task-file %s --required-output fxi_results/designed_sequences.fasta --required-output fxi_results/shortlist.csv --required-output fxi_results/metrics.json --required-output fxi_results/benchmark_comparison.csv --required-output fxi_results/report.md"%(L,R,TASK))["output"])
# export tool catalog
EXP="/home/boltzmann10/.sci/skills/monoclonal-main-execution/scripts/export_tool_catalog.py"
print(terminal("python3 %s --help 2>&1 | head -50"%EXP)["output"])