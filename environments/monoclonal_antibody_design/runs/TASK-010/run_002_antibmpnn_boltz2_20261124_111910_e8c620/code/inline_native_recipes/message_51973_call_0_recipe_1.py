import json, os, glob, hashlib
ROOT = '/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design'
entries=[]
base=os.path.join(ROOT,'runs_w2/antibmpnn_design')
for cid in sorted(os.listdir(base)):
    d=os.path.join(base,cid)
    if not os.path.isdir(d): continue
    fas=glob.glob(os.path.join(d,'seqs','*.fa'))
    entries.append({'complex_id':cid,'n_fa':len(fas),'completed':os.path.exists(os.path.join(d,'completed.json')),
                    'fa_sha256':[hashlib.sha256(open(f,'rb').read()).hexdigest() for f in fas[:2]]})
json.dump(entries, open(os.path.join(ROOT,'runs_w2/antibmpnn_design_manifest.json'),'w'), indent=2)
print('manifest entries', len(entries), 'with fa', sum(1 for e in entries if e['n_fa']>0))
