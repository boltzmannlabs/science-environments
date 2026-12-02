import sqlite3, glob, json, os
for p in glob.glob('/home/boltzmann10/.sci/subagent-runs/*.json'):
    try:
        d=json.load(open(p))
    except: continue
    blob=json.dumps(d)
    if 'task_015' in blob or 'il36r' in blob or '6f00358e' in blob or any(x in blob for x in ['sa-0-f1baafa9','sa-1-c47a3239','sa-0-4eeec49b','sa-0-45bb9d85']):
        print(os.path.basename(p), '| run_id=',d.get('run_id'),'| specialist=',d.get('specialist'),'| status=',d.get('status'),'| parent=',d.get('parent_run_id'))
