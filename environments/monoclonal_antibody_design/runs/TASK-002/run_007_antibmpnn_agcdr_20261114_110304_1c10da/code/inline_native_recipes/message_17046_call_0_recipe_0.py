# H5 reconstruction control v3 analysis: full scFv prediction vs 35TL
import sys, json
sys.path.insert(0,'.')
import numpy as np
from collections import OrderedDict
from prep_design_inputs import parse_protein, THREE2ONE, kabsch

SCRATCH='/home/boltzmann10/.sci/cache/scratch/task002'
exp = parse_protein(f'{SCRATCH}/35TL.pdb')
pred = parse_protein(f'{SCRATCH}/h5_control_v3_raw/boltz_outputs/boltz_results_1/predictions/1/1_model_0.pdb')
seq = lambda rs: ''.join(THREE2ONE[r['resn']] for r in rs.values())

exp_ag = OrderedDict((k[1],r) for k,r in exp.items() if k[0]=='A')
exp_vh = OrderedDict((k[1],r) for k,r in exp.items() if k[0]=='B')
exp_vl = OrderedDict((k[1],r) for k,r in exp.items() if k[0]=='C')
pred_a = OrderedDict((k[1],r) for k,r in pred.items() if k[0]=='A')
pred_b = OrderedDict((k[1],r) for k,r in pred.items() if k[0]=='B')

link='AGGGGSGGGGSGGGS'
vh_exp_seq, vl_exp_seq = seq(exp_vh), seq(exp_vl)
full_scfv = vh_exp_seq + link + vl_exp_seq
scfv_pred = seq(pred_b)
print('pred B length', len(scfv_pred), 'expected full scFv', len(full_scfv))
print('identity:', scfv_pred == full_scfv)

# predicted scFv local numbering 1..242: VH 1..120, link 121..135, VL 136..242
vh_len=120; link_len=15; vl_len=107
pred_scfv_res = list(pred_b.values())
pred_vh = {i+1: pred_scfv_res[i] for i in range(vh_len)}
pred_vl = {i+1: pred_scfv_res[vh_len+link_len+i] for i in range(vl_len)}

ca = lambda r: np.array(r['atoms']['CA'])

# --- antigen self-fit ---
common = sorted(set(exp_ag) & set(pred_a))
P = np.array([ca(pred_a[i]) for i in common]); Q = np.array([ca(exp_ag[i]) for i in common])
R, t, rmsd_ag = kabsch(P, Q)
print(f'PD-L1 CA RMSD (self-aligned): {rmsd_ag:.3f} A over {len(common)} res')

# --- global: all chains fitted together (predicted -> experimental) ---
# exp VH resseq 3..117 -> local 1..115; exp VL resseq 3..107 -> local 1..105
def exp_to_local(resseq, exp_min): return resseq - exp_min + 1
vh_min, vl_min = min(exp_vh), min(exp_vl)
pairs = []
for i in common: pairs.append((ca(pred_a[i]), ca(exp_ag[i])))
for i in sorted(exp_vh):
    j = exp_to_local(i, vh_min)
    if j in pred_vh: pairs.append((ca(pred_vh[j]), ca(exp_vh[i])))
for i in sorted(exp_vl):
    j = exp_to_local(i, vl_min)
    if j in pred_vl: pairs.append((ca(pred_vl[j]), ca(exp_vl[i])))
P = np.array([p for p,_ in pairs]); Q = np.array([q for _,q in pairs])
Rg, tg, rmsd_global = kabsch(P, Q)
print(f'GLOBAL complex CA RMSD vs 35TL: {rmsd_global:.3f} A over {len(P)} residues')

# antigen-frame antibody placement error
Rag, tag, _ = kabsch(np.array([ca(pred_a[i]) for i in common]), np.array([ca(exp_ag[i]) for i in common]))
err_vh = np.sqrt(np.mean([np.sum((Rag@ca(pred_vh[exp_to_local(i,vh_min)])+tag - ca(exp_vh[i]))**2) for i in sorted(exp_vh) if exp_to_local(i,vh_min) in pred_vh]))
err_vl = np.sqrt(np.mean([np.sum((Rag@ca(pred_vl[exp_to_local(i,vl_min)])+tag - ca(exp_vl[i]))**2) for i in sorted(exp_vl) if exp_to_local(i,vl_min) in pred_vl]))
print(f'antigen-frame placement: VH {err_vh:.3f} A, VL {err_vl:.3f} A')

# per-CDR (declared chain-local boundaries)
cdrs = {'H1':(26,33),'H2':(51,58),'H3':(97,109),'L1':(24,29),'L2':(50,55),'L3':(89,97)}
per_cdr={}
for name,(a,b) in cdrs.items():
    edict = exp_vh if name[0]=='H' else exp_vl
    plocal = pred_vh if name[0]=='H' else pred_vl
    mn = min(edict)
    ds=[]
    for i in sorted(edict):
        j = exp_to_local(i, mn)
        if a<=j<=b and j in plocal:
            ds.append(np.sum((Rg@ca(plocal[j])+tg - ca(edict[i]))**2))
    r=float(np.sqrt(np.mean(ds)))
    per_cdr[name]=dict(rmsd=round(r,3), n=len(ds))
    print(f'  {name}: {r:.3f} A ({len(ds)} res)')

# interface recovery
def iface(ra, rb, cutoff=5.0):
    A=[(k,np.array(x)) for k,r in ra.items() for n,x in r['atoms'].items() if not n.startswith('H')]
    B=[np.array(x) for r in rb.values() for n,x in r['atoms'].items() if not n.startswith('H')]
    out=set()
    for k,x in A:
        for y in B:
            if (x-y).dot(x-y)<=cutoff*cutoff: out.add(k); break
    return out
exp_ab = {**{f'H{i}':r for i,r in exp_vh.items()}, **{f'L{i}':r for i,r in exp_vl.items()}}
exp_int = iface(exp_ag, exp_ab)
pred_ag_t = OrderedDict((k, dict(resn=r['resn'], atoms={n: Rg@np.array(x)+tg for n,x in r['atoms'].items() if not n.startswith('H')})) for k,r in pred_a.items())
pred_vh_t = {i: dict(resn=r['resn'], atoms={n: Rg@np.array(x)+tg for n,x in r['atoms'].items() if not n.startswith('H')}) for i,r in pred_vh.items()}
pred_vl_t = {i: dict(resn=r['resn'], atoms={n: Rg@np.array(x)+tg for n,x in r['atoms'].items() if not n.startswith('H')}) for i,r in pred_vl.items()}
pred_ab = {**{f'H{i}':r for i,r in pred_vh_t.items()}, **{f'L{i}':r for i,r in pred_vl_t.items()}}
pred_int = iface(pred_ag_t, pred_ab)
rec = len(exp_int & pred_int)/len(exp_int)
print(f'PD-L1 interface-residue recovery: {len(exp_int & pred_int)}/{len(exp_int)} = {rec:.3f}')
print('  exp:', sorted(exp_int)); print('  pred:', sorted(pred_int))

import json as J
rec_out = dict(
  comparison='Boltz2 prediction of full H5 scFv (120aa VH + 15aa G4S linker + 107aa VL, framework-completed termini) + PD-L1 vs 35TL cryo-EM',
  pdl1_ca_rmsd_selfaligned=round(rmsd_ag,3),
  global_complex_ca_rmsd=round(rmsd_global,3),
  antigen_frame_placement=dict(VH=round(float(err_vh),3), VL=round(float(err_vl),3)),
  per_cdr=per_cdr,
  interface_recovery=dict(n_exp=len(exp_int), n_pred=len(pred_int), recovered=len(exp_int&pred_int), fraction=round(rec,3)),
  confidence=dict(iptm=0.9265, protein_iptm=0.9265, complex_plddt=0.9208, complex_iplddt=0.9044),
  benchmark=dict(metric='H5 AF3-predicted vs cryo-EM global CA RMSD', published_A=1.25))
J.dump(rec_out, open(f'{SCRATCH}/h5_control_v3_analysis.json','w'), indent=2)
print('saved h5_control_v3_analysis.json')
