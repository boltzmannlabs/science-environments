#!/usr/bin/env python3
"""Matched ABodyBuilder2 native-control scRMSD vs experimental 6PPG Fv.

Frozen protocol (recorded before outcomes in predictor_qualification_v1.json):
- reference: 6PPG chains H 1-123 (VH), L 1-108 (VL)
- predicted: ABodyBuilder2 output for native VH/VL
- Kabsch fit on VH+VL framework excluding HCDR1 (26-33), HCDR2 (51-58),
  HCDR3 (97-112) and VL 24-34/50-56/89-97
- atoms: backbone N, CA, C, O; regions hcdr1/hcdr2/hcdr3/hcdr123/fv
- units Angstrom, lower better; sequence identity verified before scoring.
"""
import json, sys, hashlib
import numpy as np
from Bio.PDB import PDBParser

REC = sys.argv[1]
native = json.load(open(REC + '/inputs/native_cdrs.json'))
pred_path = REC + '/il17a_results/abb2_native_control.pdb'
ref_path = REC + '/inputs/6ppg.pdb'
parser = PDBParser(QUIET=True)
pred = parser.get_structure('pred', pred_path)
ref = parser.get_structure('ref', ref_path)

def chain_seq(chain):
    return ''.join(r.get_resname() for r in chain)  # placeholder; use Bio.SeqUtils

from Bio.SeqUtils import seq1
def seq_of(chain):
    return ''.join(seq1(r.get_resname()) for r in chain if r.id[0] == ' ')

# Identify chains in predicted structure
pchains = {c.id: c for c in pred[0]}
rchains = {c.id: c for c in ref[0]}
print('pred chains', list(pchains), 'ref chains', list(rchains))

# predicted ABodyBuilder2 uses A/B typically; map by sequence identity
vh, vl = native['vh_seq'], native['vl_seq']
pmap = {}
for cid, ch in pchains.items():
    s = seq_of(ch)
    if s == vh: pmap['H'] = cid
    elif s == vl: pmap['L'] = cid
    elif vh.startswith(s) or s.startswith(vh[:100]): pmap.setdefault('H', cid)
    elif vl.startswith(s) or s.startswith(vl[:100]): pmap.setdefault('L', cid)
print('pred map', pmap)
assert 'H' in pmap and 'L' in pmap, f'could not map predicted chains: {[(c,seq_of(ch)[:30]) for c,ch in pchains.items()]}'

def backbone(ch, positions):
    """Return N,CA,C,O coordinates for given 1-based residue positions present in chain."""
    coords = []
    for i in positions:
        try:
            r = ch[(' ', i, ' ')]
        except KeyError:
            continue
        for atom in ('N', 'CA', 'C', 'O'):
            if atom in r:
                coords.append(r[atom].coord.copy())
    return np.array(coords)

# reference positions: H 1-123, L 1-108 (native prefix)
H = list(range(1, 124)); L = list(range(1, 109))
# framework mask (positions to FIT): exclude CDRs on H, VL loops
h_cdr = set(range(26,34)) | set(range(51,59)) | set(range(97,113))
l_loop = set(range(24,35)) | set(range(50,57)) | set(range(89,98))
fit_H = [i for i in H if i not in h_cdr]
fit_L = [i for i in L if i not in l_loop]
# region definitions
regions = {
 'hcdr1': [('H', list(range(26,34)))],
 'hcdr2': [('H', list(range(51,59)))],
 'hcdr3': [('H', list(range(97,113)))],
 'hcdr123': [('H', sorted(h_cdr))],
 'fv': [('H', H), ('L', L)],
}

# Build fit coordinate sets (reference and predicted) with matched atom ordering.
# ABodyBuilder2 uses IMGT insertion codes (e.g. 111A, 112A/B), so residue-ID
# lookup is unsafe. Reference and predicted sequences are identical, so align
# by sequential residue index instead.
def seq_res(chain):
    return [r for r in chain if r.id[0] == ' ']

refH, refL = rchains['H'], rchains['L']
predH, predL = pchains[pmap['H']], pchains[pmap['L']]
SEQ = {(id(refH)):seq_res(refH), id(refL):seq_res(refL),
       id(predH):seq_res(predH), id(predL):seq_res(predL)}

def coords_for(chain_ref, chain_pred, positions):
    a, b = [], []
    rl = SEQ[id(chain_ref)]; pl = SEQ[id(chain_pred)]
    for i in positions:
        if i-1 >= len(rl) or i-1 >= len(pl):
            continue
        rr, rp = rl[i-1], pl[i-1]
        for atom in ('N','CA','C','O'):
            if atom in rr and atom in rp:
                a.append(rr[atom].coord.copy()); b.append(rp[atom].coord.copy())
    return np.array(a), np.array(b)
# sequence identity verification
psH = seq_of(predH); psL = seq_of(predL)
print('seq identity H:', psH[:123] == vh, 'L:', psL[:108] == vl)

# Kabsch fit on framework
R_a, P_a = [], []
for ch_r, ch_p, pos in [(refH, predH, fit_H), (refL, predL, fit_L)]:
    a,b = coords_for(ch_r, ch_p, pos)
    R_a.append(a); P_a.append(b)
Rfit = np.vstack(R_a); Pfit = np.vstack(P_a)
assert len(Rfit) == len(Pfit) and len(Rfit) > 50
Pc, Rc = Pfit.mean(0), Rfit.mean(0)
P0, R0 = Pfit - Pc, Rfit - Rc
Hmat = P0.T @ R0
U, S, Vt = np.linalg.svd(Hmat)
d = np.sign(np.linalg.det(Vt.T @ U.T))
rot = U @ np.diag([1,1,d]) @ Vt
trans = Rc - Pc @ rot
def apply(x): return x @ rot + trans

def scrmsd(ch_r, ch_p, positions):
    a,b = coords_for(ch_r, ch_p, positions)
    if len(a) < 4: return None
    b2 = apply(b)
    return float(np.sqrt(np.mean(np.sum((a-b2)**2, axis=1))))

result = {}
for name, specs in regions.items():
    vals=[]
    for cname, pos in specs:
        cr, cp = (refH,predH) if cname=='H' else (refL,predL)
        v = scrmsd(cr, cp, pos)
        if v is not None: vals.append(v)
    result[name] = round(float(np.mean(vals)),4) if vals else None

out = {
 'predictor':'ABodyBuilder2 (ImmuneBuilder 1.2)',
 'scope':'antigen-free 6PPG Fv geometry; NOT IL-17A binding',
 'protocol':'single Kabsch fit on VH+VL framework excluding HCDR1/2/3 and VL 24-34/50-56/89-97; N/CA/C/O backbone; Angstrom',
 'sequence_identity_verified': {'H':psH[:123]==vh,'L':psL[:108]==vl},
 'native_control_scrmsd_A': result,
 'artifacts':{
   'predicted_pdb':pred_path,
   'reference_pdb':ref_path,
   'pred_sha256':hashlib.sha256(open(pred_path,'rb').read()).hexdigest(),
   'ref_sha256':hashlib.sha256(open(ref_path,'rb').read()).hexdigest(),
 }
}
json.dump(out, open(REC+'/il17a_results/matched_scrmsd_v1.json','w'), indent=2)
print(json.dumps(result, indent=2))
