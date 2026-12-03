# H5 control v3 analysis, take 2: sequence-anchored residue correspondence
import sys, json
sys.path.insert(0,'.')
import numpy as np
from collections import OrderedDict
from prep_design_inputs import parse_protein, THREE2ONE, kabsch

SCRATCH='/home/boltzmann10/.sci/cache/scratch/task002'
exp = parse_protein(f'{SCRATCH}/35TL.pdb')
pred = parse_protein(f'{SCRATCH}/h5_control_v3_raw/boltz_outputs/boltz_results_1/predictions/1/1_model_0.pdb')
aa = lambda rs: ''.join(THREE2ONE[r['resn']] for r in rs)

exp_ag_list = [(k[1],r) for k,r in exp.items() if k[0]=='A']
exp_vh_list = [(k[1],r) for k,r in exp.items() if k[0]=='B']
exp_vl_list = [(k[1],r) for k,r in exp.items() if k[0]=='C']
pred_a_list = [r for k,r in pred.items() if k[0]=='A']
pred_b_list = [r for k,r in pred.items() if k[0]=='B']

seq_ag, seq_vh, seq_vl = aa([r for _,r in exp_ag_list]), aa([r for _,r in exp_vh_list]), aa([r for _,r in exp_vl_list])
pred_ag_seq, pred_scfv_seq = aa(pred_a_list), aa(pred_b_list)

def subseq_map(observed, full):
    """Map each index (0-based) of observed to its index in full (subsequence)."""
    m, j = [], 0
    for i, c in enumerate(observed):
        while j < len(full) and full[j] != c:
            j += 1
        assert j < len(full), f'alignment failed at {i}'
        m.append(j); j += 1
    return m

# construct definitions (as submitted)
LINK='AGGGGSGGGGSGGGS'
full_vh = 'EVQLVESGGGLVQPGGSLRLSCAASSIDLEMYKIHWVRQAPGKGLEWVARINVGFDVTRYADSVKGRFTISADTSKNTAYLQMNSLRAEDTAVYYCWPYSIVMLPFHGYWGQGTLVTVSS'
full_vl = 'DIQMTQSPSSLSASVGDRVTITCRASQDVGKDVAWYQQKPGKAPKLLIYYYKFLYSGVPSRFSGSRSGTDFTLTISSLQPEDFATYYCLNANTGGITFGQGTKVEIK'
construct = full_vh + LINK + full_vl
print('pred scFv == construct:', pred_scfv_seq == construct, len(pred_scfv_seq), len(construct))

# H5 observed VH should match construct VH region (may miss EV, VSS)
m_vh = subseq_map(seq_vh, full_vh)          # exp VH idx -> full VH pos (0-based)
m_vl = subseq_map(seq_vl, full_vl)          # exp VL idx -> full VL pos
m_ag = subseq_map(seq_ag, pred_ag_seq)      # exp AG idx -> pred AG pos (identical seq)
print(f'aligned: VH {len(m_vh)} obs -> full {m_vh[0]+1}..{m_vh[-1]+1}; '
      f'VL {len(m_vl)} obs -> full {m_vl[0]+1}..{m_vl[-1]+1}; AG {len(m_ag)}')

# predicted residue positions: scFv = VH 1..120 | link 121..135 | VL 136..242 (1-based)
VH_N, VL_N = 120, 107
def pred_vh_of(pos1):  # pos1 = 1-based full VH position
    return pred_b_list[pos1-1]
def pred_vl_of(pos1):  # 1-based full VL position
    return pred_b_list[VH_N+len(LINK)+pos1-1]

ca = lambda r: np.array(r['atoms']['CA'])

# ---- PD-L1 self-fit (sequence-anchored) ----
P = np.array([ca(pred_a_list[m_ag[i]]) for i in range(len(exp_ag_list))])
Q = np.array([ca(r) for _,r in exp_ag_list])
Rag, tag, rmsd_ag = kabsch(P, Q)
print(f'PD-L1 CA RMSD self-aligned: {rmsd_ag:.3f} A ({len(P)} res)')

# ---- global fit over all observed residues ----
pairsP, pairsQ = [], []
for i in range(len(exp_ag_list)):
    pairsP.append(ca(pred_a_list[m_ag[i]])); pairsQ.append(Q[i])
for i,(rs,r) in enumerate(exp_vh_list):
    pairsP.append(ca(pred_vh_of(m_vh[i]+1))); pairsQ.append(ca(r))
for i,(rs,r) in enumerate(exp_vl_list):
    pairsP.append(ca(pred_vl_of(m_vl[i]+1))); pairsQ.append(ca(r))
P2, Q2 = np.array(pairsP), np.array(pairsQ)
Rg, tg, rmsd_global = kabsch(P2, Q2)
print(f'GLOBAL complex CA RMSD vs 35TL: {rmsd_global:.3f} A ({len(P2)} res)')

# ---- antigen-frame antibody placement ----
def place_err(mp, exp_list, getter, R, t):
    ds=[np.sum((R@ca(getter(mp[i]+1))+t - ca(r))**2) for i,(_,r) in enumerate(exp_list)]
    return float(np.sqrt(np.mean(ds)))
err_vh = place_err(m_vh, exp_vh_list, pred_vh_of, Rag, tag)
err_vl = place_err(m_vl, exp_vl_list, pred_vl_of, Rag, tag)
print(f'antigen-frame placement: VH {err_vh:.3f} A, VL {err_vl:.3f} A')

# ---- per-CDR (construct-local boundaries) ----
cdrs = {'H1':(26,33),'H2':(51,58),'H3':(97,109),'L1':(24,29),'L2':(50,55),'L3':(89,97)}
per_cdr={}
for name,(a,b) in cdrs.items():
    if name[0]=='H':
        ds=[np.sum((Rg@ca(pred_vh_of(m_vh[i]+1))+tg - ca(r))**2)
            for i,(_,r) in enumerate(exp_vh_list) if a<=m_vh[i]+1<=b]
    else:
        ds=[np.sum((Rg@ca(pred_vl_of(m_vl[i]+1))+tg - ca(r))**2)
            for i,(_,r) in enumerate(exp_vl_list) if a<=m_vl[i]+1<=b]
    r_=float(np.sqrt(np.mean(ds))); per_cdr[name]=dict(rmsd=round(r_,3), n=len(ds))
    print(f'  {name}: {r_:.3f} A ({len(ds)} res)')

# ---- interface recovery ----
def iface(resA, resB, cutoff=5.0):
    A=[(k,np.array(x)) for k,r in resA.items() for n,x in r['atoms'].items() if not n.startswith('H')]
    B=[np.array(x) for r in resB for n,x in r['atoms'].items() if not n.startswith('H')]
    out=set()
    for k,x in A:
        for y in B:
            if (x-y).dot(x-y)<=cutoff*cutoff: out.add(k); break
    return out
exp_ab_res = {**{f'H{m_vh[i]+1}':r for i,(_,r) in enumerate(exp_vh_list)},
              **{f'L{m_vl[i]+1}':r for i,(_,r) in enumerate(exp_vl_list)}}
exp_int = iface(OrderedDict((f'A{m_ag[i]+1}', r) for i,(_,r) in enumerate(exp_ag_list)), exp_ab_res)
pred_ag_t = {f'A{m_ag[i]+1}': dict(atoms={n: Rg@np.array(x)+tg for n,x in r['atoms'].items() if not n.startswith('H')}) for i,(_,r) in enumerate(exp_ag_list)}
def trans_list(lst):
    return [dict(atoms={n: Rg@np.array(x)+tg for n,x in r['atoms'].items() if not n.startswith('H')}) for r in lst]
pred_ab_res = {**{f'H{m_vh[i]+1}':r for i,r in enumerate(trans_list([r for _,r in exp_vh_list]))},
               **{f'L{m_vl[i]+1}':r for i,r in enumerate(trans_list([r for _,r in exp_vl_list]))}}
pred_int = iface(pred_ag_t, list(pred_ab_res.values()))
rec=len(exp_int&pred_int)/len(exp_int)
print(f'PD-L1 interface recovery: {len(exp_int & pred_int)}/{len(exp_int)} = {rec:.3f}')
print('  exp :', sorted(exp_int))
print('  pred:', sorted(pred_int))

# hotspots in construct numbering: study numbering s -> construct pos = s+? (exp resseq s ↔ pred pos m_ag[i]+1)
rec_out = dict(
  comparison='Boltz2 full H5 scFv(120+15+107, framework-completed termini)+PD-L1 vs 35TL cryo-EM; sequence-anchored mapping',
  pdl1_ca_rmsd_selfaligned=round(rmsd_ag,3),
  global_complex_ca_rmsd=round(rmsd_global,3),
  antigen_frame_placement=dict(VH=round(err_vh,3), VL=round(err_vl,3)),
  per_cdr=per_cdr,
  interface_recovery=dict(n_exp=len(exp_int), n_pred=len(pred_int), recovered=len(exp_int&pred_int), fraction=round(rec,3), exp_residues=sorted(exp_int), pred_residues=sorted(pred_int)),
  confidence=dict(iptm=0.9265, protein_iptm=0.9265, complex_plddt=0.9208, complex_iplddt=0.9044),
  published_benchmark=dict(metric='H5 AF3-predicted vs cryo-EM global CA RMSD', value_A=1.25))
json.dump(rec_out, open(f'{SCRATCH}/h5_control_v3_analysis.json','w'), indent=2)
print('saved')
