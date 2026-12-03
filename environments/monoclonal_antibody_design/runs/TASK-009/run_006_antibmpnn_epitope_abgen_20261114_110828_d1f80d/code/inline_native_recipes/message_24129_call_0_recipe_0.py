import csv
from pathlib import Path
from collections import Counter
B = Path("/home/boltzmann10/science-environments/environments/antibody_design")
AA={'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
seqs={}; seen=set()
for ln in open(B/"src/task_009_trem2_scfv_design/run_002_epitope_abgen/inputs/trem2_antibody_HL.pdb"):
    if ln.startswith("ATOM") and ln[12:16].strip()=="CA":
        k=(ln[21],int(ln[22:26]))
        if k in seen: continue
        seen.add(k); seqs.setdefault(ln[21],[]).append(AA[ln[17:20].strip()])
REF_L = "".join(seqs["L"])
MASK_L = set(range(27,33))|set(range(50,53))|set(range(89,98))
d = B/"results/task_009_trem2_scfv_design/run_003_epitope_abgen_local/raw/antibmpnn_corr_sample000"
rows = list(csv.DictReader(open(d/"antibmpnn_results.csv")))
c = Counter(); examples = {}
for j, r in enumerate(rows, 1):
    vl = r["light_chain"]
    dL = [(p, REF_L[p-1], vl[p-1]) for p in range(1,108) if REF_L[p-1] != vl[p-1]]
    outm = [p for p,_,_ in dL if p not in MASK_L]
    nc = [p for p,_,b in dL if b=="C"]
    reason = ("mask" if outm else "") + ("cys" if nc else "")
    c[reason or "PASS"] += 1
    if outm: examples.setdefault(tuple(outm[:8]), []).append(j)
print(dict(c))
print("outside-mask L positions (example):", list(examples)[:3])
