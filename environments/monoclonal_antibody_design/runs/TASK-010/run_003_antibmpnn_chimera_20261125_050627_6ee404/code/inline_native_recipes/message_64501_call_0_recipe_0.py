from sci_tools import terminal
import json, hashlib
NR="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/single_target_4g6j_20261126T072534Z"
LED=f"python3 /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py --root {NR}"
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
r=terminal(f"{LED} validate --stage ST1_generate --evidence {NR}/work/st1_evidence.json 2>&1",timeout=30);print("ST1 validate:",r["output"][:500])
# replace failed ST5 with v2 (versioned output path + changed params)
st5={"id":"ST5_findings_v2","workflow":"WF_SHARED_FINDINGS","operation":"record_findings_dispositions","tool":"ledger.py","version":"runtime",
 "parameters":{"task":"disposition every imported finding (interface repair: missing driver created)"},
 "inputs":[{"path":"work/verified_inputs.json","from_stage":"ST0_inputs_verify","role":"verified_inputs"}],
 "depends_on":["ST0_inputs_verify"],"outputs":[{"path":"work/findings_disposition_v2.json","role":"dispositions"}],
 "required_endpoints":[],"kind":"local","command":["/home/boltzmann10/anaconda3/bin/python","code/ST5_findings.py"],"cwd":".",
 "resources":{"cpu":2,"ram_mb":2048,"gpu":False},"seed":0}
json.dump(st5,open(f"{NR}/plan_st5_v2.json","w"),indent=2)
r=terminal(f"{LED} replace-stage --stage ST5_findings --file {NR}/plan_st5_v2.json --reason 'Interface failure: declared driver file did not exist; now created, same scientific operation, versioned output path.' 2>&1",timeout=30)
print("replace:",r["output"][:400])
