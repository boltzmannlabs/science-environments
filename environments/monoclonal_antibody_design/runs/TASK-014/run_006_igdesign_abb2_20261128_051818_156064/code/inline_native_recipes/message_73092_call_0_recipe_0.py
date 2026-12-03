from sci_tools import terminal
import shutil,os,json,hashlib
N="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/alternatives_20261128T170632Z"
L="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
# archive current phase ledger intact
arc=N+"/.execution_archive_pre_abb2"
if not os.path.exists(arc):
    shutil.copytree(N+"/.execution",arc)
print("archived",os.path.exists(arc+"/ledger.sqlite3"))
# move original active ledger dir aside, init fresh
shutil.move(N+"/.execution", N+"/.execution_superseded_pre_abb2")
TASK="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/tasks/monoclonal_antibody_design/task_014_fxi_igdesign_cdr_redesign.md"
V="results/fxi_results_v2"
o=terminal("python3 %s --root %s init --task-id task_014_fxi_igdesign_cdr_redesign --task-file %s --required-output %s/designed_sequences.fasta --required-output %s/shortlist.csv --required-output %s/metrics.json --required-output %s/benchmark_comparison.csv --required-output %s/report.md"%(L,N,TASK,V,V,V,V,V))
print("init",o["output"][:400])