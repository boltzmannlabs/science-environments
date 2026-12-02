import csv
from pathlib import Path
RES = Path("/home/boltzmann10/science-environments/environments/antibody_design/results/task_009_trem2_scfv_design/run_003_epitope_abgen_local/raw")
REF_VH = "SMEVQLLESGGGLVSPGGSLRLSCAASGFTFSYYYMGWVRQAPGKGLEWVSGISPSSGYTYYADSVKGRFTISRDNSKNTLYLQMNSLRAEDTAVYYCARYYYGYYYSHMDYWGQGTLVTVSS"
REF_H = REF_VH[2:]
MASK_H = set(range(26,34))|set(range(51,59))|set(range(97,111))
d = RES/"antibmpnn_corr_sample000"
rows = list(csv.DictReader(open(d/"antibmpnn_results.csv")))
from collections import Counter
c = Counter()
for j, r in enumerate(rows, 1):
    vh = r["heavy_chain"]
    dH = [(p, REF_H[p-1], vh[p-1]) for p in range(1,122) if REF_H[p-1] != vh[p-1]]
    out_mask = [p for p,_,_ in dH if p not in MASK_H]
    newcys = [p for p,_,b in dH if b=="C"]
    c["mask_viol" if out_mask else "mask_ok"] += 1
    if out_mask and j <= 3:
        print(f"cand{j} outside-mask H positions: {out_mask[:12]} (of {len(out_mask)})")
print(dict(c))
