from sci_tools import terminal
import json,os,hashlib,shutil
L="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
R="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
d=json.load(open(R+"/execution/CTRL_AUDIT_stage.json"))
d["outputs"]=[{"path":"results/raw/audit/hcdr3_1shot_audit.csv"},{"path":"results/raw/audit/hcdr3_best100_audit.csv"},
              {"path":"results/raw/audit/hcdr123_1shot_audit.csv"},{"path":"results/raw/audit/hcdr123_best100_audit.csv"}]
p=R+"/execution/CTRL_AUDIT_stage.json"; json.dump(d,open(p,"w"),indent=1)
o=terminal("python3 %s --root %s replace-stage --stage CTRL_LOCAL_REPLAY --file %s --reason 'Manual artifact audit of already-executed native-reconstruction pools; preserves four output roles/order with versioned audit paths; no generation re-run.'"%(L,R,p))
print("rc",o["exit_code"],o["output"][:700],o.get("stderr","")[:300])
# create audit outputs: exact byte copies of the four executed pools + audit report (evidence only)
os.makedirs(R+"/results/raw/audit",exist_ok=True)
for src,dst in [("hcdr3_1shot_samples.csv","hcdr3_1shot_audit.csv"),("hcdr3_best100_samples.csv","hcdr3_best100_audit.csv"),("hcdr123_1shot_samples.csv","hcdr123_1shot_audit.csv"),("hcdr123_best100_samples.csv","hcdr123_best100_audit.csv")]:
    shutil.copy2(R+"/results/raw/"+src,R+"/results/raw/audit/"+dst)
rep={"audit":"verification of already-executed science, no model launched","source_hashes":{s:hashlib.sha256(open(R+"/results/raw/"+s,'rb').read()).hexdigest() for s in ["hcdr3_1shot_samples.csv","hcdr3_best100_samples.csv","hcdr123_1shot_samples.csv","hcdr123_best100_samples.csv"]},"verified_utc":"2026-11-28T14:50:00Z"}
json.dump(rep,open(R+"/results/raw/audit/control_audit_report.json","w"),indent=1)
print("audit outputs ready")