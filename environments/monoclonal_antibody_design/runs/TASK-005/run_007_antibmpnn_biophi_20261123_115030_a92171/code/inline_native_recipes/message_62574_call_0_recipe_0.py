import json, sqlite3
from pathlib import Path
home=Path("/home/boltzmann10/.sci")
runs=['sa-0-e1ae86ab','sa-0-622346b7','sa-0-3fd8e7f6','sa-0-7f876940','sa-1-37705cfe','sa-0-c50ad710']
db=sqlite3.connect(f"file:{home}/state.db?mode=ro",uri=True); db.row_factory=sqlite3.Row
for rid in runs:
    f=home/'subagent-runs'/f'{rid}.json'
    if not f.exists():
        print(rid,"NO RECEIPT FILE"); continue
    r=json.loads(f.read_text())
    # find consumed envelope
    env=[]
    for (content,) in db.execute("SELECT content FROM messages WHERE session_id=? AND role='tool' AND tool_name='delegate_task'",(r.get('parent_session_id'),)):
        try: p=json.JSONDecoder().raw_decode((content or '').lstrip())[0]
        except Exception: continue
        for it in p.get('results',[]) or []:
            if isinstance(it,dict) and it.get('run_id')==rid:
                env.append((it.get('status'),it.get('schema_valid'),it.get('specialist')))
    print(f"{rid} | {r.get('specialist')} | {r.get('status')} | parent={r.get('parent_run_id')} | consumed={env}")
db.close()