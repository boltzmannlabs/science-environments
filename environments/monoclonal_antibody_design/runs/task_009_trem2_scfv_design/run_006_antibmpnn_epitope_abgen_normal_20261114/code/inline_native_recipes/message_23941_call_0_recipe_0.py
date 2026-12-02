import json, torch
from pathlib import Path
SRC = Path("/home/boltzmann10/science-environments/environments/antibody_design/src/task_009_trem2_scfv_design/run_003_epitope_abgen_local")
ft = torch.load(SRC/"inputs/local_run1/features/2025-11-16-prod-subset/000_trem2_ref_scFv_T009_platform.pt", map_location="cpu", weights_only=False) if False else torch.load(SRC/"inputs/local_run1/features/000_trem2_ref_scFv_T009_platform.pt", map_location="cpu", weights_only=False)
rkeys = ft["residue_keys"]
# index of each residue key
idx = {k:i for i,k in enumerate(rkeys)}
def pos(k): return int(k.rsplit(':',1)[1])
H_idx = [(k,i) for k,i in idx.items() if ':H:' in k]
print("H residues:", len(H_idx), "first5:", [k.rsplit(':',1)[1] for k,_ in H_idx[:5]], "last3:", [k.rsplit(':',1)[1] for k,_ in H_idx[-3:]])
# check actual design positions per chain from design_mask
dm = ft["design_mask"].bool().numpy()
H_des = sorted(pos(k) for k,i in H_idx if dm[i])
print("H designed:", H_des)
L_des = sorted(pos(k) for k,i in idx.items() if ':L:' in k and dm[i])
print("L designed:", L_des)
# get imgt cdr ranges from the numbering dict
n = ft["imgt_numbering"]
for ch in n:
    for cdr, info in n[ch].get("cdrs", {}).items():
        print(ch, cdr, [f"{r['start']}-{r['end']}" for r in info["ranges"]])
# verify sequence: extract H/L from input PDB vs feature aatype
AA3to1={'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
def pdb_seq(p):
    seqs={}; seen=set()
    for ln in open(p):
        if ln.startswith("ATOM") and ln[12:16].strip()=="CA":
            ch,rn=ln[21],int(ln[22:26]); res=ln[17:20].strip()
            if (ch,rn) in seen: continue
            seen.add((ch,rn)); seqs.setdefault(ch,[]).append((rn,AA3to1.get(res,'X')))
    return seqs
ip = pdb_seq(SRC/"outputs/local_run1/input_complex.pdb")
print("input H len:", len(ip['H']), "range", ip['H'][0][0], ip['H'][-1][0], "first10:", "".join(x[1] for x in ip['H'][:10]))
vocab = ft["aa_vocab"]
fseq = "".join(vocab[int(i)] for i in ft["aatype"])
# reconstruct feature H/L order: residue_keys order
Hk = [k for k in rkeys if ':H:' in k]; Lk=[k for k in rkeys if ':L:' in k]
fH = "".join(vocab[int(ft['aatype'][idx[k]])] for k in Hk)
fL = "".join(vocab[int(ft['aatype'][idx[k]])] for k in Lk)
pH = "".join(x[1] for x in ip['H']); pL = "".join(x[1] for x in ip['L'])
print("H match:", fH == pH, "| L match:", fL == pL)
if fH != pH:
    print("feature H:", fH[:60]); print("pdb H   :", pH[:60])
print("H first residues pdb:", [(r,aa) for r,aa in ip['H'][:8]])
print("H 25-36 pdb:", [(r,aa) for r,aa in ip['H'] if 25<=r<=36])
