import json
from pathlib import Path
B = Path("/home/boltzmann10/science-environments/environments/antibody_design")
three2one = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
def pdb_seqs(p):
    seqs = {}
    for ln in open(p):
        if ln.startswith("ATOM") and ln[12:16].strip() == "CA":
            seqs.setdefault(ln[21], "")
            seqs[ln[21]] += three2one.get(ln[17:20].strip(), "X")
    return seqs
# what sequence DOES each model carry, vs payload?
P = json.load(open("/home/boltzmann10/.sci/cache/scratch/task009_boltz2_payloads.json"))
for cand in ("cand07","cand10","cand13","cand33"):
    for p in sorted((B / "results/task_009_trem2_scfv_design/run_001_antibmpnn_matched").rglob(f"{cand}_scFv_TREM2_boltz2.pdb")):
        seqs = pdb_seqs(p)
        scfv = max(seqs.values(), key=len)
        intended = P[f"task009_trem2_{cand}_boltz2"][1]
        diffs = [(i, scfv[i], intended[i]) for i in range(245) if scfv[i] != intended[i]]
        # also check: is the model actually the REFERENCE sequence?
        fa = {}
        for l in open(B / "results/task_009_trem2_scfv_design/run_001_antibmpnn_matched/trem2_results/designed_sequences.fasta"):
            if l.startswith(">"): cur = l[1:].split()[0]; fa[cur] = ""
            else: fa[cur] += l.strip()
        ref = fa["reference_golden-gecko-stone"]
        print(cand, p.parent.name, "| n_diffs_vs_intended:", len(diffs), "| ==reference:", scfv == ref)
        if cand == "cand10":
            print("   first 8 diffs:", diffs[:8])
