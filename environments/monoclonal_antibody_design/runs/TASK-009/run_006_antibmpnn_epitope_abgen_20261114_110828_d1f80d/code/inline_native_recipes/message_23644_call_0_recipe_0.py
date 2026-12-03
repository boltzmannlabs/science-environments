# Where does m10's VH[0:40] appear in the intended bundle? It matched designed_sequences.fasta!
from pathlib import Path
B = Path("/home/boltzmann10/science-environments/environments/antibody_design")
three2one = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
def pdb_scfv(p):
    seqs = {}
    for ln in open(p):
        if ln.startswith("ATOM") and ln[12:16].strip() == "CA":
            seqs.setdefault(ln[21], ""); seqs[ln[21]] += three2one.get(ln[17:20].strip(), "X")
    return max(seqs.values(), key=len)
m10 = pdb_scfv(B / "results/task_009_trem2_scfv_design/run_001_antibmpnn_matched/structures/cand10/cand10_scFv_TREM2_boltz2.pdb")
vh10 = m10[2:123]
fa = {}
for l in open(B / "results/task_009_trem2_scfv_design/run_001_antibmpnn_matched/trem2_results/designed_sequences.fasta"):
    if l.startswith(">"): cur = l[1:].split()[0]; fa[cur] = ""
    else: fa[cur] += l.strip()
for k, s in fa.items():
    if s[2:123] == vh10: print("cand10-model VH == FASTA entry:", k)
# so cand10/cand33 models carry ANOTHER candidate's VH. Which one? and cand07/13?
m07 = pdb_scfv(B / "results/task_009_trem2_scfv_design/run_001_antibmpnn_matched/structures/cand07/cand07_scFv_TREM2_boltz2.pdb")
vh07 = m07[2:123]; vl07 = m07[138:245]; vl10 = m10[138:245]
for k, s in fa.items():
    if s[2:123] == vh07: print("cand07-model VH == FASTA entry:", k)
    if s[138:245] == vl07: print("cand07-model VL == FASTA entry:", k)
    if s[138:245] == vl10: print("cand10-model VL == FASTA entry:", k)
    if s == m07: print("FULL m07 ==", k)
    if s == m10: print("FULL m10 ==", k)
