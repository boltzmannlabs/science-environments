import json, sqlite3
from pathlib import Path
home=Path("/home/boltzmann10/.sci")
REC=Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent/benchmark_recovery_20261126T050919Z")

# 1) Coordinator native return body (contains leaf findings inline) - find in state.db
db=sqlite3.connect(f"file:{home}/state.db?mode=ro",uri=True); db.row_factory=sqlite3.Row
coord_session=None
for r in db.execute("SELECT session_id FROM subagent_runs WHERE run_id='sa-0-622346b7'") if False else []:
    pass
# run receipt has session_id
cr=json.loads((home/'subagent-runs/sa-0-622346b7.json').read_text())
coord_session=cr['session_id']
print("coordinator session:",coord_session)
# find assistant final message with findings
msgs=list(db.execute("SELECT id,role,content,tool_calls FROM messages WHERE session_id=? AND role='assistant' ORDER BY id DESC LIMIT 10",(coord_session,)))
print("recent assistant messages:",[(m['id'],(m['content'] or '')[:60].replace(chr(10),' ')) for m in msgs])
db.close()

# 2) Task006 BioPhi route files
t6=Path("/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design/run_001_ppiflow_antibmpnn_boltz2/evaluation/native/humanness")
print("\n=== Task006 humanness dir ===")
for p in sorted(t6.rglob('*')):
    if p.is_file(): print(" ",p.relative_to(t6),p.stat().st_size)
