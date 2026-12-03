import sqlite3, json, re
HOME='/home/boltzmann10/.sci'
db=sqlite3.connect(f'file:{HOME}/state.db?mode=ro',uri=True)
targets={'sa-0-13eeb670','sa-1-6f7568c3','sa-2-70f8dcf6','sa-0-3106166c','sa-0-3f0a7c5d'}
# scan ALL sessions' delegate_task tool messages for these run ids with completed status
sessions=db.execute("SELECT DISTINCT session_id FROM messages WHERE role='tool' AND tool_name='delegate_task'").fetchall()
for (sid,) in sessions:
    found=[]
    for (content,) in db.execute("SELECT content FROM messages WHERE session_id=? AND role='tool' AND tool_name='delegate_task'",(sid,)):
        c=content or ''
        if c.startswith('<persisted-output>'):
            m=re.search(r'Full output saved to: (\S+)',c)
            # preview may show an id
            for rid in targets:
                if rid in c: found.append((rid,'persisted-preview-only'))
            continue
        try: d=json.loads(c)
        except Exception: continue
        for item in d.get('results',[]) or []:
            if isinstance(item,dict) and item.get('run_id') in targets:
                found.append((item.get('run_id'),item.get('status')))
    if found:
        print(sid, found)
