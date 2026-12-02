from sci_tools import terminal
import json, hashlib, os, datetime, time
RR="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/benchmark_recovery_20261126T050919Z"
B=f"{RR}/chimera_cdr_results"
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
LED=f"python3 /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py --root {RR}"
snap=json.loads(terminal(f"{LED} check-complete",timeout=30)["output"])
import sys; sys.path.insert(0,'/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime')
from ledger import Ledger
l=Ledger(RR); st=l.status()
validated_at=max((float(s.get('updated',0)) for s in st['stages'] if s.get('state')=='completed' and not s.get('superseded_by')),default=0)
print("validated_at:",validated_at, time.strftime('%Y-%m-%d %H:%M:%S',time.gmtime(validated_at)), "now:",time.time(),time.strftime('%Y-%m-%d %H:%M:%S',time.gmtime(time.time())))
man={
 "task_id":"task_010_chimera_epitope_conditioned_cdr_design",
 "recovery_id":"benchmark_recovery_20261126T050919Z",
 "purpose":"post-validation independent result review of benchmark recovery bundle",
 "frozen_at":datetime.datetime.now(datetime.timezone.utc).isoformat(),
 "stage_validation_epoch":validated_at,
 "criteria_freeze_sha256":sha(f"{RR}/criteria_freeze.json"),
 "plan_sha256":"7b89106889fd133b1bf5cbc5384055c5dfdded46e1ad87bf5bdda076de88913a",
 "results_snapshot":snap["results_sha256"],
 "bundle":B,
 "artifacts":[{"path":os.path.join(B,f),"sha256":sha(os.path.join(B,f)),"bytes":os.path.getsize(os.path.join(B,f))} for f in sorted(os.listdir(B)) if os.path.isfile(os.path.join(B,f))],
 "supporting":{
   "criteria_freeze":f"{RR}/criteria_freeze.json",
   "chronology":f"{RR}/work/chronology_evidence.json",
   "dispositions":f"{RR}/work/findings_disposition_v2.json",
   "plan":f"{RR}/plan_recovery_v1.json",
   "research_records":f"{RR}/research_records",
 },
 "review_focus":[
  "C1: no reference-derived rank labeled prospective; generator top1 UNAVAILABLE; PARENT-0001 perturbation check N/A with reason",
  "C2: no matched superiority claim; dual-source MEAN rows retained with provenance; metric-version skew excluded",
  "C3: W2 fixed-backbone conditioning separate; W1 n=74 / W2 n=75 denominators preserved",
  "C4: original validated science preserved; criteria frozen before artifacts; all findings dispositioned",
  "Held arms WF-B/WF-C: exact blockers recorded, not silently waived"
 ]
}
p=f"{RR}/work/recovery_review_manifest.json"
json.dump(man,open(p,'w'),indent=2)
print("manifest:",p,"sha:",sha(p)[:12],"n_artifacts:",len(man['artifacts']))
