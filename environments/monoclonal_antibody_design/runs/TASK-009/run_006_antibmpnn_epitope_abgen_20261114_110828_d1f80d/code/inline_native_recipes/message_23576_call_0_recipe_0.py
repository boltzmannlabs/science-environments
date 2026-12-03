import json, hashlib
# 1) Saved literal payloads
P = json.load(open("/home/boltzmann10/.sci/cache/scratch/task009_boltz2_payloads.json"))
# 2) Intended FASTA (bundle of record)
fa = {}
cur = None
for l in open("/home/boltzmann10/science-environments/environments/antibody_design/results/task_009_trem2_scfv_design/run_001_antibmpnn_matched/trem2_results/designed_sequences.fasta"):
    if l.startswith(">"): cur = l[1:].split()[0]; fa[cur] = ""
    else: fa[cur] += l.strip()
# 3) Primary generation CSV (40 rows)
import csv
rows = list(csv.DictReader(open("/home/boltzmann10/science-environments/environments/antibody_design/src/task_009_trem2_scfv_design/run_001_antibmpnn_matched/outputs_antibmpnn_run2/antibmpnn_results.csv")))
print("gen rows:", len(rows))
LINK = "GGGGSGGGGSGGGGS"; SM = "SM"
for name, seqs in sorted(P.items()):
    cand = name.split("_")[2]
    trem2, scfv_sub = seqs[0], seqs[1]
    intended = fa[cand + "_T009-C" + cand[-2:]] if cand + "_T009-C" + cand[-2:] in fa else fa.get(cand)
    # match payload scFv to intended FASTA / generation rows
    row_match = [i+1 for i, r in enumerate(rows) if SM + r["heavy_chain"] + LINK + r["light_chain"] == scfv_sub]
    print(f"{cand}: payload==intendedFASTA: {scfv_sub == intended} | payload==genrows(1-based): {row_match} | len {len(scfv_sub)}")
    if scvf_sub := None: pass
