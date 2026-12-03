import json, urllib.request, urllib.error, re, time, os
key = re.search(r'[A-Za-z0-9_-]{64}', open('/home/boltzmann10/.sci/profiles/monoclonal_antibody_design_tools/.env').read()).group(0)
def get(doc):
    req = urllib.request.Request('https://nodeapis.boltzmann.co/api/result',
        data=json.dumps({'docId': doc, 'job_name': 'Boltz2'}).encode(),
        headers={'Authorization': "[REDACTED]" + key, 'Content-Type': 'application/json'}, method='GET')
    try:
        return json.load(urllib.request.urlopen(req, timeout=45))
    except urllib.error.HTTPError as e:
        return {'err': e.code}
doc='6af8925d239a6b9f38bec737'
for i in range(40):
    r = get(doc)
    if 'err' not in r:
        od = r.get('OutputData') or {}
        os.makedirs('/home/boltzmann10/.sci/cache/scratch/task002/eval_agcdr1_cand4b_raw', exist_ok=True)
        json.dump(r, open('/home/boltzmann10/.sci/cache/scratch/task002/eval_agcdr1_cand4b_raw/result.json','w'), indent=1)
        zp = od.get('zip_path')
        link = zp.get('download_link') if isinstance(zp, dict) else None
        if isinstance(link, list): link = link[0] if link else None
        if link:
            with urllib.request.urlopen(urllib.request.Request(link), timeout=300) as resp:
                data = resp.read()
            open('/home/boltzmann10/.sci/cache/scratch/task002/eval_agcdr1_cand4b_raw/zip_path.zip','wb').write(data)
            os.system('cd /home/boltzmann10/.sci/cache/scratch/task002 && unzip -o -q eval_agcdr1_cand4b_raw/zip_path.zip -d eval_agcdr1_cand4b_raw/full')
        print('READY')
        break
    time.sleep(30)
else:
    print('TIMEOUT')
# quick score
import sys
sys.path.insert(0, '/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_002_pdl1_epitope_targeted_scfv_design/run1_epitope_abgen/code')
from prep_design_inputs import parse_protein, THREE2ONE
import numpy as np
EPI = {35,36,37,38,39,40,41,42,43,45,46,47,48,49,50,51,52,94,95,96,97,98,99,100,105,106,107,108}
d='/home/boltzmann10/.sci/cache/scratch/task002/eval_agcdr1_cand4b_raw/full/boltz_outputs/boltz_results_1/predictions/1'
conf=json.load(open(f'{d}/confidence_1_model_0.json'))
pred=parse_protein(f'{d}/1_model_0.pdb')
ag=[r for k,r in pred.items() if k[0]=='A']
scfv=[r for k,r in pred.items() if k[0]=='B']
seq=''.join(THREE2ONE[r['resn']] for r in scfv)
want=json.load(open('/home/boltzmann10/.sci/cache/scratch/task002/agcdr1_eval_candidates.json'))[4]['scfv']
def iface(ant, ab, cutoff=5.0):
    A=[(rs,np.array(x)) for rs,r in ant.items() for n,x in r['atoms'].items() if not n.startswith('H')]
    B=[np.array(x) for r in ab for n,x in r['atoms'].items() if not n.startswith('H')]
    out=set()
    for rs,x in A:
        for y in B:
            if (x-y).dot(x-y)<=cutoff*cutoff: out.add(rs); break
    return out
ifc=iface({i+1:r for i,r in enumerate(ag)}, scfv)
epi=sorted(ifc & EPI); hs=sorted(ifc & set([37,39,41,96,98]))
print(f"cand4b: echo={seq==want} ipTM {conf['iptm']:.4f} pLDDT {conf['complex_plddt']:.4f} epi {len(epi)}/28 hotspots {hs}")
