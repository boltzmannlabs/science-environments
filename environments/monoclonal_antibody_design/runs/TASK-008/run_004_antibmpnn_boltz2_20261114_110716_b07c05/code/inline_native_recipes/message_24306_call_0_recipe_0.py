import hashlib, json, re
ROOT='.'
TASK='task_008_egfr_scfv_design'
def sha(p):
    h=hashlib.sha256()
    with open(p,'rb') as f:
        for b in iter(lambda:f.read(1<<20),b''): h.update(b)
    return h.hexdigest()
for run in ('run_001','run_002','run_003'):
    # 1) run.json: full_config sha + agent-config sha side by side
    rj=f'results/{TASK}/{run}/run.json'
    d=json.load(open(rj))
    full_sha=sha(f'src/{TASK}/{run}/inputs/execution_records/full_config.json')
    agent_sha=sha(f'configs/{TASK}/{run}.json')
    ev=d['evidence']
    ev['full_config_sha256']=full_sha                      # actual immutable snapshot SHA (new unambiguous field)
    ev['agent_config_file']='configs/'+TASK+'/'+run+'.json'
    ev['agent_config_sha256']=agent_sha                    # five-key agent config SHA, retained separately
    ev.pop('config_snapshot_sha256',None)                  # remove ambiguous field
    ev.pop('config_file',None)                             # superseded by agent_config_file
    json.dump(d,open(rj,'w'),indent=2)
    # 2) run.yaml: scientific_record sha + quoted lane scalar (run_003 only)
    yp=f'src/{TASK}/{run}/run.yaml'
    t=open(yp).read()
    t=re.sub(r'(scientific_record:\n  path: [^\n]+\n)', r'\1  sha256: '+sha(rj)+'\n', t)
    if run=='run_003':
        t=t.replace("lane: open-source (recorded fallback: endpoints defined on ESMFold/ProteinMPNN)",
                    'lane: "open-source (recorded fallback: endpoints defined on ESMFold/ProteinMPNN)"')
    open(yp,'w').write(t)
    print(run,'| full_config',full_sha[:12],'| run.json',sha(rj)[:12],'| yaml updated')
