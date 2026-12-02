import csv
from pathlib import Path
from collections import Counter
REF_VL = "DIQMTQSPSSLSASVGDRVTITCRASQSISSYLNWYQQKPGKAPKLLIYAASSLQSGVPSRFSGSGSGTDFTLTISSLQPEDFATYYCQQSRSGLHTFGQGTLVTVSS"
for i in range(4):
    d = Path(f"/home/boltzmann10/science-environments/environments/antibody_design/results/task_009_trem2_scfv_design/run_003_epitope_abgen_local/raw/antibmpnn_corr panels".replace(" panels","_panel_check"))
    d = Path(f"/home/boltzmann10/science-environments/environments/antibody_design/results/task_009_trem2_scfv_design/run_003_epitope_abgen_local/raw/antibmpnn_corr_sample{i:03d}")
    rows = list(csv.DictReader(open(d/"antibmpnn_results.csv")))
    c = Counter()
    for r in rows:
        vl = r["light_chain"]
        for p in range(1,108):
            if REF_VL[p-1] != vl[p-1]:
                c[p] += 1
    print(i, sorted(c.items())[:40])
