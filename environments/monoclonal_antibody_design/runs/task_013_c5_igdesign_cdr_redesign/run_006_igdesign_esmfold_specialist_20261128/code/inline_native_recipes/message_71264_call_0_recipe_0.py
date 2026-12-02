import json, hashlib
from pathlib import Path
RUN=Path("/home/boltzmann10/new_agent_scienece_env/antibody_design/task_013_c5_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z")
rec={"repair":"repair_20261128T134526Z","at":"2026-11-28T14:09:13Z",
 "ledger_check_complete":{"complete":True,"reasons":[],"plan_sha256":"3c2f8bcb8a2127d3b44ec58aedb7dd914720e83358a39ad71e3d45ec31b33aeb","results_sha256":"03384ddd2b1b41e9fb66399a21d1790f6ca18c18594768d97ef0790a842c8b4f"},
 "controller_closure":{"complete":True,"reasons":[]},"controller_tick_action":"verified_complete",
 "corrected_antigen_reaffirmation":{"native_run_id":"sa-0-41d1507e","parent":"sa-0-a275cb15","entry":"sa-0-f8867736","record_sha256":"15b647a3412b5dcbdf020f48457cd1cef70b2ecc9ad5e527318ee0879a7b6450","field_match_to_canonical":True,"delivered_in_native_parent":True},
 "fresh_result_review":{"native_run_id":"sa-0-d91a91f4","coordinator":"sa-0-55e0b445","entry":"sa-0-8d26dda3","started_at":1795874490.0888221,"stage_validated_at":1795874335.7314668,"fully_returned_review_chain":True,"record_sha256":"794c644c6f3b35826451df8dacccbacd471f2f1e0da4e5090d783e2f97ca6eed"},
 "returns_verified":6,"findings_total":59,"stages":7,"artifact_backup":"execution/ledger_backups/repair_20261128T134526Z",
 "scientific_artifacts_changed":False,"unrecoverable_blockers":[],
 "disposition":"both gates proven complete; no eligible work remains"}
(RUN/"execution/REPAIR_CLOSURE.json").write_text(json.dumps(rec,indent=2))
# refresh status file key hashes/IDs
st=json.loads((RUN/"monitor/COMPLETE_STATUS.json").read_text())
st["native_run_ids"]["corrected_antigen_reaffirmation"]="sa-0-41d1507e"
st["native_run_ids"]["fresh_result_review"]="sa-0-d91a91f4"
st["controller_closure"]={"complete":True,"reasons":[],"tick_action":"verified_complete"}
(RUN/"monitor/COMPLETE_STATUS.json").write_text(json.dumps(st,indent=2))
# verify scientific deliverables unchanged vs ledger evidence
import sqlite3
c=sqlite3.connect(str(RUN/".execution/ledger.sqlite3"))
ev=json.loads(c.execute("select evidence from stages where id='R6_report'").fetchone()[0])
ok=all(hashlib.sha256((RUN/a["path"]).resolve().read_bytes()).hexdigest()==a["sha256"] for a in ev["artifacts"])
print("scientific deliverables match R6 evidence:",ok)
print("repair closure written")
