from sci_tools import terminal
import json, hashlib, datetime, sys
NR="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/single_target_4g6j_20261126T072534Z"
B=f"{NR}/chimera_cdr_results"
def sha(p):return hashlib.sha256(open(p,'rb').read()).hexdigest()
sys.path.insert(0,'/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime')
from ledger import Ledger
l=Ledger(NR);st=l.status()
v=max((float(s.get('updated',0)) for s in st['stages'] if s.get('state')=='completed' and not s.get('superseded_by')),default=0)
LED=f"python3 /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py --root {NR}"
snap=json.loads(terminal(f"{LED} check-complete",timeout=30)["output"])
man={"task_id":"task_010_chimera_epitope_conditioned_cdr_design","run_id":"single_target_4g6j_20261126T072534Z",
 "purpose":"post-validation independent result review","frozen_at":datetime.datetime.now(datetime.timezone.utc).isoformat(),
 "stage_validation_epoch":v,"results_snapshot":snap["results_sha256"],
 "prospective_freeze_sha256":sha(f"{NR}/work/prospective_freeze.json"),
 "bundle":B,
 "artifacts":[{"path":f"{B}/{f}","sha256":sha(f"{B}/{f}"),"bytes":__import__('os').path.getsize(f"{B}/{f}")} for f in sorted(__import__('os').listdir(B)) if __import__('os').path.isfile(f"{B}/{f}")],
 "supporting":{"freeze":f"{NR}/work/prospective_freeze.json","verified":f"{NR}/work/verified_inputs.json","independence":f"{NR}/runs/freeze/independence_test_v2.json","per_candidate":f"{NR}/runs/evaluation/per_candidate.csv","control":f"{NR}/runs/evaluation/control.json","pins":f"{NR}/work/pin_reconciliation.json"},
 "review_focus":["pinned inputs restored and verified; exact 4g6j_H_L_A single case","prospective freeze chronology before scoring; independence test; generator top-1 vs retrospective best-of-K separated","positive control AAR=1/RMSD~0/F1=1; 16 candidates scored, eligibility by construction metrics labelled","benchmark contextual; no case-matched comparator; no target/metric substitution","no other cases run; prior 75-case panel kept separate"]}
p=f"{NR}/work/review_manifest.json";json.dump(man,open(p,'w'),indent=2)
print("manifest:",p,"sha:",sha(p)[:12],"validated_at:",v,"now:",__import__('time').time())
