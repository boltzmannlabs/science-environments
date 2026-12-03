from sci_tools import terminal
r=terminal("""
/home/boltzmann10/anaconda3/bin/python - <<'PY'
import json,glob,os
home='/home/boltzmann10/.sci'
# find the subagent run files for the post-validation chain
for rid in ['sa-0-2c81f6bc','sa-0-ecb006b7','sa-0-bae83969']:
    files=glob.glob(home+'/subagent-runs/'+rid+'*.json')
    print(rid,[os.path.basename(f) for f in files])
PY
echo '=== native envelope for coordinator ==='
/home/boltzmann10/anaconda3/bin/python - <<'PY'
import sqlite3,json
home='/home/boltzmann10/.sci'
with sqlite3.connect('file:'+home+'/state.db?mode=ro',uri=True) as db:
    rows=db.execute(\"SELECT session_id,tool_name,substr(content,1,400) FROM messages WHERE role='tool' AND tool_name='delegate_task' AND instr(content,'sa-0-ecb006b7')>0\").fetchall()
for r in rows[-3:]:
    print(r[0],str(r[2])[:300])
PY
""", timeout=30)
print(r["output"][:3500])
