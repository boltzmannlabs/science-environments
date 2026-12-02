# interface recovery only, sequence-anchored, predicted residues transformed
import sys, json
sys.path.insert(0,'.')
import numpy as np
from collections import OrderedDict
from prep_design_inputs import parse_protein, THREE2ONE, kabsch
SCRATCH='/home/boltzmann10/.sci/cache/scratch/task002'
exp = parse_protein(f'{SCRATCH}/35TL.pdb')
pred = parse_protein(f'{SCRATCH}/h5_control_v3_raw/boltz_outputs/boltz_results_1/predictions/1/1_model_0.pdb')
aa = lambda rs: ''.join(THREE2ONE[r['resn']] for r in rs)
exp_ag=[(k[1],r) for k,r in exp.items() if k[0]=='A']
exp_vh=[(k[1],r) for k,r in exp.items() if k[0]=='B']
exp_vl=[(k[1],r) for k,r in exp.items() if k[0]=='C']
pred_a=[r for k,r in pred.items() if k[0]=='A']
pred_b=[r for k,r in pred.items() if k[0]=='B']
seq=lambda l: aa([r for _,r in l]) if l and isinstance(l[0],tuple) else aa(l)
m=lambda obs, full: [j for j in range(len(full)) if full[j] in set(obs)] # not robust; do proper
def subseq_map(observed, full):
    out,j=[],0
    for c in observed:
        while full[j]!=c: j+=1
        out.append(j); j+=1
    return out
m_ag=subseq_map(aa([r for _,r in exp_ag]), aa(pred_a))
m_vh=subseq_map(aa([r for _,r in exp_vh]), 'EVQLVESGGGLVQPGGSLRLSCAASSIDLEMYKIHWVRQAPGKGLEWVARINVGFDVTRYADSVKGRFTISADTSKNTAYLQMNSLRAEDTAVYYCWPYSIVMLPFHGYWGQGTLVTVSS')
m_vl=subseq_map(aa([r for _,r in exp_vl]), 'DIQMTQSPSSLSASVGDRVTITCRASQDVGKDVAWYQQKPGKAPKLLIYYYKFLYSGVPSRFSGSRSGTDFTLTISSLQPEDFATYYCLNANTGGITFGQGTKVEIK')
ca=lambda r: np.array(r['atoms']['CA'])
# global transform: recompute
P=[];Q=[]
for i,(_,r) in enumerate(exp_ag): P.append(ca(pred_a[m_ag[i]])); Q.append(ca(r))
pv=lambda p: pred_b[p-1]
pl=lambda p: pred_b[120+15+p-1]
for i,(_,r) in enumerate(exp_vh): P.append(pv(m_vh[i]+1)['atoms']['CA'] and ca(pv(m_vh[i]+1))); Q.append(ca(r))
for i,(_,r) in enumerate(exp_vl): P.append(ca(pl(m_vl[i]+1))); Q.append(ca(r))
P,Q=np.array(P),np.array(Q)
Rg,tg,rmsd=kabsch(P,Q)
def iface(resA, resB, cutoff=5.0):
    A=[(k,np.array(x)) for k,r in resA.items() for n,x in r['atoms'].items() if not n.startswith('H')]
    B=[np.array(x) for r in resB for n,x in r['atoms'].items() if not n.startswith('H')]
    out=set()
    for k,x in A:
        ok=False
        for y in B:
            if (x-y).dot(x-y)<=cutoff*cutoff: ok=True; break
        if ok: out.add(k)
    return out
exp_int = iface(OrderedDict((f'A{rs}',r) for rs,r in exp_ag),
                [r for _,r in exp_vh]+[r for _,r in exp_vl])
pred_ag_t = {f'A{m_ag[i]+1}': dict(atoms={n:Rg@np.array(x)+tg for n,x in r['atoms'].items() if not n.startswith('H')}) for i,(_,r) in enumerate(exp_ag)}
pred_vh_t = {m_vh[i]+1: dict(atoms={n:Rg@np.array(x)+tg for n,x in pv(m_vh[i]+1)['atoms'].items() if not n.startswith('H')}) for i,_ in enumerate(exp_vh)}
pred_vl_t = {m_vl[i]+1: dict(atoms={n:Rg@np.array(x)+tg for n,x in pl(m_vl[i]+1)['atoms'].items() if not n.startswith('H')}) for i,_ in enumerate(exp_vl)}
pred_int = iface(pred_ag_t, list(pred_vh_t.values())+list(pred_vl_t.values()))
rec=len(exp_int&pred_int)/len(exp_int)
print(f'PD-L1 interface recovery: {len(exp_int & pred_int)}/{len(exp_int)} = {rec:.3f}')
print('  exp :', sorted(exp_int)); print('  pred:', sorted(pred_int))
# merge into saved analysis
d=json.load(open(f'{SCRATCH}/h5_control_v3_analysis.json'))
d['interface_recovery']=dict(n_exp=len(exp_int), n_pred=len(pred_int), recovered=len(exp_int&pred_int), fraction=round(rec,3), exp_residues=sorted(exp_int), pred_residues=sorted(pred_int))
json.dump(d, open(f'{SCRATCH}/h5_control_v3_analysis.json','w'), indent=2)
print(json.dumps({k:v for k,v in d.items() if k!='interface_recovery'}, indent=1))
