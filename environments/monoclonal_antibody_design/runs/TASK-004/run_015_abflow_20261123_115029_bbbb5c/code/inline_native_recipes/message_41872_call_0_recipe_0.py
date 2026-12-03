import json
R='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction'
d=json.load(open(R+'/execution/plan.json'))
# find and fix non-dict entries in inputs/outputs
for s in d['stages']:
    for k in ('inputs','outputs'):
        fixed=[]
        for item in s[k]:
            if isinstance(item,str):
                print('fixing string entry in',s['id'],k,':',item[:60])
                if 'placeholder-note' in item or 'note' in item:
                    continue  # drop pure note strings
                fixed.append({'path':item})
            else:
                fixed.append(item)
        s[k]=fixed
json.dump(d,open(R+'/execution/plan.json','w'),indent=1)
print('fixed; verify all dict now:')
d=json.load(open(R+'/execution/plan.json'))
ok=all(isinstance(x,dict) for s in d['stages'] for k in ('inputs','outputs') for x in s[k])
print('all entries dicts:',ok)
