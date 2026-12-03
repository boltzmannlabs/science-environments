import json, os, hashlib
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign'
D=ROOT+'/research/returns'
leaves=['antigen-researcher-v2','antibody-tool-scout-v2','antibody-workflow-scientist-v2','monoclonal-benchmark-analyst','evidence_review_task011']
cur={f:hashlib.sha256(open(D+'/'+f+'.json','rb').read()).hexdigest() for f in leaves}
print('current hashes:')
for f,h in cur.items(): print('  ',f,h[:12])
print('\ncross-references:')
for f in leaves:
    d=json.load(open(D+'/'+f+'.json'))
    for a in d.get('artifacts',[]):
        base=os.path.basename(a['path']).replace('.json','')
        if base in leaves and base!=f:
            print(f,'->',base,'recorded',a['sha256'][:12],'actual',cur[base][:12],'MATCH' if a['sha256']==cur[base] else 'MISMATCH')
