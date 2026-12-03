from sci_tools import terminal
import json,hashlib,os
N="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/alternatives_20261128T170632Z"
L="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
c=json.loads(terminal("python3 %s --root %s check-complete"%(L,N))["output"])
print("check-complete",json.dumps(c,indent=1)[:700])
files=["results/fxi_results/designed_sequences.fasta","results/fxi_results/shortlist.csv","results/fxi_results/metrics.json","results/fxi_results/benchmark_comparison.csv","results/fxi_results/report.md","results/scrmsd_6hhc_phase.json","results/panel_phase.json","src/results/control_checks.json","configs/phase_plan.json","configs/freeze_timestamp_erratum.json"]
man={"phase":"alternatives_20261128T170632Z","plan_sha256":c["plan_sha256"],"results_sha256":c["results_sha256"],
     "files":{f:hashlib.sha256(open(N+"/"+f,'rb').read()).hexdigest() for f in files},
     "expected": {"native_fv_A":0.8405489281921306,"best_fv_A":0.8643278092175416,"beats_native":False,
                  "workflows":["ALT_A_RESELECT","ALT_B_PARENTAWARE","ALT_EVAL_6HHC"]}}
p=N+"/review/phase_manifest.json";os.makedirs(N+"/review",exist_ok=True);json.dump(man,open(p,"w"),indent=1)
print("manifest",p,hashlib.sha256(open(p,'rb').read()).hexdigest())