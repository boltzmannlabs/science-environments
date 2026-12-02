import hashlib, re
def sha(p):
    h=hashlib.sha256()
    with open(p,'rb') as f:
        for b in iter(lambda:f.read(1<<20),b''): h.update(b)
    return h.hexdigest()
for run in ('run_001','run_002','run_003'):
    yp=f'src/task_008_egfr_scfv_design/{run}/run.yaml'
    rj=f'results/task_008_egfr_scfv_design/{run}/run.json'
    t=open(yp).read()
    t=re.sub(r'(scientific_record:\n  path: [^\n]+\n  sha256: )[0-9a-f]{64}', r'\g<1>'+sha(rj), t)
    open(yp,'w').write(t)
print('YAML scientific SHAs re-pinned')
