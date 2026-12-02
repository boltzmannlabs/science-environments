from sci_tools import terminal
import json,hashlib,os,shutil
L="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
R="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
# Block the incorrectly-created replay stage
o=terminal("python3 %s --root %s block --stage CTRL_LOCAL_REPLAY --reason 'Corrected per user instruction: no re-execution of frozen generation. This local replay stage must be replaced by a manual audit stage that verifies the four already-executed, hash-verified IgDesign pools.'"%(L,R))
print("block",o["output"][:400])
# Build manual audit stage with distinct versioned outputs
d=json.load(open(R+"/execution/CTRL_replay_stage.json"))
d["id"]="CTRL_AUDIT"
d["kind"]="manual"
d["operation"]="audit_already_executed_native_reconstruction_controls"
d["version"]="manual-artifact-audit-v1"
d.pop("command",None); d.pop("cwd",None); d.pop("resources",None)
d["outputs"]=[{"path":"results/raw/audit/hcdr3_1shot_audit.csv"},{"path":"results/raw/audit/hcdr3_best100_audit.csv"},
              {"path":"results/raw/audit/hcdr123_1shot_audit.csv"},{"path":"results/raw/audit/hcdr123_best100_audit.csv"},
              {"path":"results/raw/audit/control_audit_report.json"}]
p=R+"/execution/CTRL_AUDIT_stage.json"; json.dump(d,open(p,"w"),indent=1)
o=terminal("python3 %s --root %s replace-stage --stage CTRL_LOCAL_REPLAY --file %s --reason 'User-directed truthful reconciliation: no frozen generation re-run. New manual audit stage verifies the four already-executed native-reconstruction pools by byte/hash identity and records AAR control evidence; distinct versioned audit outputs.'"%(L,R,p))
print("replace",o["output"][:700],o.get("stderr","")[:300])