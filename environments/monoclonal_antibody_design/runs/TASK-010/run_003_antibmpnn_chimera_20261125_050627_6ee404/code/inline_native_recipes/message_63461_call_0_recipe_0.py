from sci_tools import terminal
r=terminal("""
/home/boltzmann10/anaconda3/bin/python - <<'PY'
import json
# Compare the two coordinator envelopes: one good (053929) one typo (053815)
home='/home/boltzmann10/.sci'; import sqlite3
with sqlite3.connect('file:'+home+'/state.db?mode=ro',uri=True) as db:
    for sid in ['20261126_053929_886397','20261126_053815_3e7286']:
        rows=db.execute(\"SELECT substr(content,1,1500) FROM messages WHERE session_id=? AND role='tool' AND tool_name='delegate_task'\",(sid,)).fetchall()
        for (c,) in rows[-2:]:
            o=json.loads(c)
            for it in o.get('results',[]):
                print(sid,'run_id',it.get('run_id'),'schema_valid',it.get('schema_valid'),'status',it.get('status'))
PY
""", timeout=30)
print(r["output"][:2000])
