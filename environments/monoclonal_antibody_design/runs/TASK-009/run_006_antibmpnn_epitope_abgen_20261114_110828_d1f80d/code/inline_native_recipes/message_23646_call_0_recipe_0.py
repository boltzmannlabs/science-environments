# Models: VL = reference VL. VH of models matches NO fasta entry and NO gen row. Diff models vs reference VH:
from pathlib import Path
B = Path("/home/boltzmann10/science-environments/environments/antibody_design")
three2one = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
def pdb_scfv(p):
    seqs = {}
    for ln in open(p):
        if ln.startswith("ATOM") and ln[12:16].strip() == "CA":
            seqs.setdefault(ln[21], ""); seqs[ln[21]] += three2one.get(ln[17:20].strip(), "X")
    return max(seqs.values(), key=len)
fa = {}
for l in open(B / "results/task_009_trem2_scfv_design/run_001_antibmpnn_matched/trem2_results/designed_sequences.fasta"):
    if l.startswith(">"): cur = l[1:].split()[0]; fa[cur] = ""
    else: fa[cur] += l.strip()
ref = fa["reference_golden-gecko-stone"]
for cand in ("cand07", "cand10"):
    m = pdb_scfv(B / f"results/task_009_trem2_scfv_design/run_001_antibmpnn_matched/structures/{cand}/{cand}_scFv_TREM2_boltz2.pdb")
    d = [(i+1, m[2+i], ref[2+i]) for i in range(121) if m[2+i] != ref[2+i]]
    print(cand, "model-VH vs ref-VH diffs:", len(d), d)
