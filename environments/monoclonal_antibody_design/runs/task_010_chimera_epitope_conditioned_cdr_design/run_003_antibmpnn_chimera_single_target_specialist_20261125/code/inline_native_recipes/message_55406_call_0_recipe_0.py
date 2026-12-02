from sci_tools import terminal
import json
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design"
LED=f"python3 /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py --root {ROOT}"
# W2_S2 replacement is manual kind -> validate directly (no execution script). Need one artifact per declared output.
ev={"stage":"W2_S2_boltz2_prediction_v2","outcome":"success",
 "summary":"Corrected Boltz-2 independent-structure pilot manifest from 3 validated msa:empty complexes (real .cif + confidence); 75 invalid rc0/.done markers retired.",
 "artifacts":[{"path":f"{ROOT}/runs_w2/boltz2_predictions_manifest.json","sha256":__import__('hashlib').sha256(open(f"{ROOT}/runs_w2/boltz2_predictions_manifest.json",'rb').read()).hexdigest()}],
 "endpoints":[]}
p=f"{ROOT}/work/w2s2_evidence.json"
json.dump(ev,open(p,'w'),indent=2)
r=terminal(f"{LED} validate --stage W2_S2_boltz2_prediction_v2 --evidence {p} 2>&1",timeout=30)
print(r["output"][:1000])
