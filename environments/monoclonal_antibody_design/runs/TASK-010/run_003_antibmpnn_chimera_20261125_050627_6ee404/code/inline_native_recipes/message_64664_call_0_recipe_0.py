from sci_tools import terminal
import json
NR="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/single_target_4g6j_20261126T072534Z"
d=json.load(open(f"{NR}/work/post_validation_review/evidence_reviewer_record.json"))
for f in d.get("findings",[]):
    print(f.get("finding_id"),"|",f.get("severity"),"|",str(f.get("claim",""))[:220])
print("\nBLOCKERS:")
for b in d.get("blockers",[]): print(" -",str(b)[:300])
