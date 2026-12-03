import sys, json, sqlite3
from pathlib import Path
sys.path.insert(0,'/home/boltzmann10/MONOCLONAL_SUBAGENT/implementation_backups/controller_resource_wake_20261121T083250Z')
import controller as C
home=Path('/home/boltzmann10/.sci')
db=sqlite3.connect(f'file:{home/"state.db"}?mode=ro',uri=True); db.row_factory=sqlite3.Row
records=[json.loads(p.read_text()) for p in sorted((home/'subagent-runs').glob('sa-*.json'))]
MAIN='20261123_115030_1fa275'
roots={d['run_id'] for d in records if d.get('parent_session_id')==MAIN}
fam=[d for d in records if d.get('root_run_id') in roots or d['run_id'] in roots]
for d in sorted(fam,key=lambda x:str(x.get('started_at'))):
    rid=d['run_id']; psid=d.get('parent_session_id')
    rows=db.execute("SELECT content FROM messages WHERE session_id=? AND role='tool' AND tool_name='delegate_task' AND instr(content,?)>0",(psid,rid)).fetchall()
    delivered=False; detail=[]
    for (content,) in rows:
        if content.lstrip().startswith('<'):
            detail.append('persisted-placeholder')
            continue
        try: obj=C.object_prefix(content)
        except Exception: obj={}
        items=obj.get('results',[]) or []
        hit=[i for i in items if isinstance(i,dict) and i.get('run_id')==rid and i.get('status')=='completed']
        if hit: delivered=True
        detail.append('json-items=%d hit=%d'%(len(items),len(hit)))
    print('{:16} {:36} psid={} delivered={} detail={}'.format(rid,str(d.get('specialist')),psid,delivered,detail))
