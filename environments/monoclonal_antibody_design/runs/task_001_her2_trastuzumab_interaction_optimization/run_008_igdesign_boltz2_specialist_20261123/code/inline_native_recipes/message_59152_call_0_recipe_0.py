import sqlite3, json, re
HOME='/home/boltzmann10/.sci'
db=sqlite3.connect(f'file:{HOME}/state.db?mode=ro',uri=True)
for sid in ['20261123_115939_efe0a8','20261123_115517_dc3607','20261124_070714_e31aa7','20261124_070539_e1c6a2','20261123_115029_258435']:
    rows=db.execute("SELECT content FROM messages WHERE session_id=? AND role='tool' AND tool_name='delegate_task'",(sid,)).fetchall()
    print(f'--- {sid}: {len(rows)} delegate_task tool messages ---')
    for (content,) in rows:
        c=(content or '')
        if c.startswith('<persisted-output>'):
            m=re.search(r'^Full output saved to: (.+)$',c,re.M)
            print('   PERSISTED:', m.group(1) if m else '?')
        else:
            try:
                d=json.loads(c)
                items=d.get('results',[]) or []
                print('   results run_ids:', [(i.get('run_id'),i.get('status')) for i in items if isinstance(i,dict)])
            except Exception as e:
                print('   unparsed:', str(e)[:80], c[:100])
