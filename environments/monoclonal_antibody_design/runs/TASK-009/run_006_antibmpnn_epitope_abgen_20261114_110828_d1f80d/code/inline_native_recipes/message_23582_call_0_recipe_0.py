# Are the four run_001 models IDENTICAL to each other (= one wrong input evaluated 4x), or 4 different wrong inputs?
from pathlib import Path
B = Path("/home/boltzmann10/science-environments/environments/antibody_design")
three2one = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
def pdb_scfv(p):
    seqs = {}
    for ln in open(p):
        if ln.startswith("ATOM") and ln[12:16].strip() == "CA":
            seqs.setdefault(ln[21], "")
            seqs[ln[21]] += three2one.get(ln[17:20].strip(), "X")
    return max(seqs.values(), key=len)
import hashlib
hs = {}
for cand in ("cand07","cand10","cand13","cand33"):
    p = B / f"results/task_009_trem2_scfv_design/run_001_antibmpnn_matched/structures/{cand}/{cand}_scFv_TREM2_boltz2.pdb"
    s = pdb_scfv(p)
    hs[cand] = hashlib.sha256(s.encode()).hexdigest()[:12]
print("model scFv sha16:", hs)
print("all four identical:", len(set(hs.values())) == 1)
# What is the mutant? Compare model vs reference fasta
fa = {}
for l in open(B / "results/task_009_trem2_scfv_design/run_001_antibmpnn_matched/trem2_results/designed_sequences.fasta"):
    if l.startswith(">"): cur = l[1:].split()[0]; fa[cur] = ""
    else: fa[cur] += l.strip()
ref = fa["reference_golden-gecko-stone"]
p = B / "results/task_009_trem2_scfv_design/run_001_antibmpnn_matched/structures/cand10/cand10_scFv_TREM2_boltz2.pdb"
m = pdb_scfv(p)
d = [(i, m[i], ref[i]) for i in range(245) if m[i] != ref[i]]
print("cand10 model vs REFERENCE diffs:", len(d), d[:12])
