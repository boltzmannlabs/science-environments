import json, os, hashlib
D='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign/research/returns'
leaves=['antigen-researcher-v2','antibody-tool-scout-v2','antibody-workflow-scientist-v2','monoclonal-benchmark-analyst','evidence_review_task011']
cur={f:hashlib.sha256(open(D+'/'+f+'.json','rb').read()).hexdigest() for f in leaves}
import copy
for f in ['antibody-workflow-scientist-v2','evidence_review_task011']:
    p=D+'/'+f+'.json'
    d=json.load(open(p))
    for a in d.get('artifacts',[]):
        base=os.path.basename(a['path']).replace('.json','')
        if base in leaves and a['sha256']!=cur[base]:
            print(f,'fix crossref',base,a['sha256'][:12],'->',cur[base][:12])
            a['sha256']=cur[base]
    # fix in findings' sources is not hash-bearing; leave
    json.dump(d,open(p,'w'),indent=2)
    print('rewrote',f,'new sha',hashlib.sha256(open(p,'rb').read()).hexdigest()[:12])
