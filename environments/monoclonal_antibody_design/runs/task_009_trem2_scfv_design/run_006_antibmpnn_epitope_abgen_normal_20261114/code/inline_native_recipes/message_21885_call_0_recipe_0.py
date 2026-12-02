# Build combined complex PDB (A=VH, B=VL, C=TREM2) with SEQRES for IgDesign
one3 = {'A':'ALA','R':'ARG','N':'ASN','D':'ASP','C':'CYS','Q':'GLN','E':'GLU','G':'GLY','H':'HIS',
        'I':'ILE','L':'LEU','K':'LYS','M':'MET','F':'PHE','P':'PRO','S':'SER','T':'THR','W':'TRP','Y':'TYR','V':'VAL'}
import os
ab = "/home/boltzmann10/science-environments/environments/antibody_design/src/task_009_trem2_scfv_design/run_002_igdesign_local/inputs/trem2_antibody_HL.pdb"
ag = "/home/boltzmann10/science-environments/environments/antibody_design/src/task_009_trem2_scfv_design/run_003_agcdr_backbone/inputs/trem2_antigen.pdb"
dst = "/home/boltzmann10/science-environments/environments/antibody_design/src/task_009_trem2_scfv_design/run_002_igdesign_local/inputs/igdesign_input_complex.pdb"

def parse(path):
    seq, atoms = "", []
    seen = set()
    for ln in open(path):
        if ln.startswith("ATOM"):
            atoms.append(ln.rstrip("\n"))
            key = (ln[21], int(ln[22:26]))
            if key not in seen:
                seen.add(key)
                seq += {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}.get(ln[17:20].strip(), 'X')
    return seq, atoms

hseq, aatoms = parse(ab)  # H then L, sequential atoms
# split H/L from antibody pdb by chain id
hat = [l for l in aatoms if l[21]=='H']; lat = [l for l in aatoms if l[21]=='L']
hseq_ = ""; seen=set()
for l in hat:
    k = int(l[22:26])
    if k not in seen: seen.add(k); hseq_ += {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}.get(l[17:20].strip(),'X')
lseq_ = ""; seen=set()
for l in lat:
    k = int(l[22:26])
    if k not in seen: seen.add(k); lseq_ += {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}.get(l[17:20].strip(),'X')
agseq_, agatoms = parse(ag)
print("VH", len(hseq_), hseq_[:10], "... VL", len(lseq_))
print("antigen (chain A in file):", len(agseq_), "residues; ends", agseq_[-10:])

hdr = ["REMARK   1 task_009 IgDesign input: trem2_antibody_HL + trem2_antigen as A/B/C with SEQRES"]
for cid, seq in (("A", hseq_), ("B", lseq_), ("C", agseq_)):
    seq3 = [one3[c] for c in seq if c in one3]
    for i in range(0, len(seq3), 13):
        chunk = seq3[i:i+13]
        hdr.append(f"SEQRES {i//13+1:>3} {cid} {len(seq3):>4}  " + " ".join(f"{c:>3}" for c in chunk))
# atoms: H->A, L->B, antigen A->C renumbered 1..N
def remap(atoms, old, new, off):
    out = []
    for l in atoms:
        l = l[:21] + new + f"{int(l[22:26])+off:4d}" + l[26:]
        out.append(l)
    return out
body = remap(hat, 'H', 'A', 0) + ["TER"] + remap(lat, 'L', 'B', 0) + ["TER"] + remap(agatoms, 'A', 'C', 0) + ["TER", "END"]
open(dst, "w").write("\n".join(hdr + body) + "\n")
print("written", dst)
