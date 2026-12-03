import sys, json
sys.path.insert(0, '.')
from prep_design_inputs import parse_protein, THREE2ONE
import numpy as np
SCRATCH='/home/boltzmann10/.sci/cache/scratch/task002'
EPI = {35,36,37,38,39,40,41,42,43,45,46,47,48,49,50,51,52,94,95,96,97,98,99,100,105,106,107,108}
HS = [37,39,41,96,98]
ctrl = json.load(open(f'{SCRATCH}/h5_control_v3_analysis.json'))
h5_res = set(ctrl['interface_recovery']['experimental_interface_resSeq'])
cands = json.load(open(f'{SCRATCH}/agcdr1_eval_candidates.json'))
def iface(ant, ab, cutoff=5.0):
    A=[(rs,np.array(x)) for rs,r in ant.items() for n,x in r['atoms'].items() if not n.startswith('H')]
    B=[np.array(x) for r in ab for n,x in r['atoms'].items() if not n.startswith('H')]
    out=set()
    for rs,x in A:
        for y in B:
            if (x-y).dot(x-y)<=cutoff*cutoff: out.add(rs); break
    return out
rows=[]
for c in cands:
    tag=f"agcdr1_cand{c['idx']}"
    d=f'{SCRATCH}/eval_{tag}_raw/full/boltz_outputs/boltz_results_1/predictions/1'
    conf=json.load(open(f'{d}/confidence_1_model_0.json'))
    pred=parse_protein(f'{d}/1_model_0.pdb')
    ag=[r for k,r in pred.items() if k[0]=='A']
    scfv=[r for k,r in pred.items() if k[0]=='B']
    seq=''.join(THREE2ONE[r['resn']] for r in scfv)
    ok = seq == c['scfv']
    ifc=iface({i+1:r for i,r in enumerate(ag)}, scfv)
    epi=sorted(ifc & EPI); hs=sorted(ifc & set(HS)); h5=sorted(ifc & h5_res)
    rows.append(dict(tag=tag, seq_ok=ok, iptm=round(conf['iptm'],4),
        plddt=round(conf['complex_plddt'],4), n_iface=len(ifc),
        epi=len(epi), epi_cov=round(len(epi)/28,3), hs=hs, h5_rec=round(len(h5)/len(h5_res),3)))
    print(f"{tag}: echo={ok} ipTM {rows[-1]['iptm']} pLDDT {rows[-1]['plddt']} iface {len(ifc)} epi {len(epi)}/28 hotspots {hs} H5rec {rows[-1]['h5_rec']}")
json.dump(rows, open(f'{SCRATCH}/agcdr1_eval_scores.json','w'), indent=1)
print('H5 control ipTM 0.9265 for reference')
