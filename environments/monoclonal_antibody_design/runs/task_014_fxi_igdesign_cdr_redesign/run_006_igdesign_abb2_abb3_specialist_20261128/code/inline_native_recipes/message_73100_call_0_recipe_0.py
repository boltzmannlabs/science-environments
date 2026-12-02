from sci_tools import terminal
import json,os,subprocess,shutil
N="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/alternatives_20261128T170632Z"
L="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
os.makedirs(N+"/review",exist_ok=True)
for f in ["import_antigen-researcher-v2.json","import_antibody-tool-scout-v2.json","import_antibody-workflow-scientist-v2.json","import_monoclonal-benchmark-analyst.json","import_monoclonal-evidence-reviewer-v2.json"]:
    r=subprocess.run(["python3",L,"--root",N,"import-return","--file",N+"/research/"+f],capture_output=True,text=True)
    print(f[:28],r.returncode,r.stdout[:100],r.stderr[:100])