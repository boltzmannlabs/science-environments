import json,glob,os
ids={'sa-0-edc69c50','sa-0-30d7d87a','sa-1-eec60c21','sa-0-066a1fa4','sa-0-6feec16d','sa-0-bf2c78c9','sa-0-8940ec42','sa-0-3ac27459'}
for p in glob.glob('/home/boltzmann10/.sci/subagent-runs/*.json'):
    try:d=json.load(open(p))
    except:continue
    if d.get('run_id') in ids:
        print(d['run_id'],d.get('specialist'),d.get('status'),'parent=',d.get('parent_run_id'))
