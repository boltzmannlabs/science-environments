import sqlite3, json
from pathlib import Path
home=Path("/home/boltzmann10/.sci")
ids=["sa-0-ffff8bd3","sa-1-d6fbc7a3","sa-0-99967fdd","sa-2-b5ed4c6f","sa-0-0d222c0c"]
with sqlite3.connect(f'file:{home/"state.db"}?mode=ro',uri=True) as db:
    sid="20261124_144438_45a10c"
    n=db.execute("SELECT count(*) FROM messages WHERE session_id=? AND role='tool' AND tool_name='delegate_task'",(sid,)).fetchone()[0]
    print("delegate_task tool messages in parent session",sid,":",n)
    # Collect all run_ids mentioned in those envelopes with status completed
    found=set()
    for (content,) in db.execute("SELECT content FROM messages WHERE session_id=? AND role='tool' AND tool_name='delegate_task'",(sid,)):
        try: env=json.loads(content)
        except: 
            try: env=json.JSONDecoder().raw_decode(content.lstrip())[0]
            except: continue
        for item in (env.get("results") or []) if isinstance(env,dict) else []:
            if isinstance(item,dict) and item.get("status")=="completed":
                found.add(item.get("run_id"))
    print("completed run_ids in envelopes:",sorted(found))
    for rid in ids:
        print(f"  {rid}: {'FOUND' if rid in found else 'MISSING from native envelopes'}")
