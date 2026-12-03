import csv
from pathlib import Path
REF_VL = "DIQMTQSPSSLSASVGDRVTITCRASQSISSYLNWYQQKPGKAPKLLIYAASSLQSGVPSRFSGSGSGTDFTLTISSLQPEDFATYYCQQSRSGLHTFGQGTLVTVSS"
MASK_L = set(range(27,33))|set(range(50,53))|set(range(89,98))
for i in range(4):
    d = Path(f"/home/boltzmann10/science-environments/environments/antibody_design/results/task_009_trem2_scfv_design/run_003_epitope_abgen_local/raw/antibmpnn_corr_sample{i:03d}")
    rows = list(csv.DictReader(open(d/"antibmpnn_results.csv")))
    from collections import Counter
    c = Counter()
    for j, r in enumerate(rows, 1):
        vl = r["light_chain"]
        dL = [(p, REF_VL[p-1], vl[p-1]) for p in range(1,108) if REF_VL[p-1] != vl[p-1]]
        outm = [p for p,_,_ in dL if p not in MASK_L]
        nc = [p for p,_,b in dL if b=="C"]
        c[("mask" if outm else "ok") + ("_cys" if nc else "")] += 1
    print(i, dict(c))
