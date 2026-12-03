import csv, json
from pathlib import Path
NATIVE = {"HCDR1": "GYIFSNYW", "HCDR2": "ILPGSGST", "HCDR3": "ARYFFGSSPNWYFDV"}
POS = {"HCDR1": (26,33), "HCDR2": (51,58), "HCDR3": (97,111)}
REF_VH = "QVQLVQSGAEVKKPGASVKVSCKASGYIFSNYWIQWVRQAPGQGLEWMGEILPGSGSTEYTENFKDRVTMTRDTSTSTVYMELSSLRSEDTAVYYCARYFFGSSPNWYFDVWGQGTLVTVSS"
REF_VL = "DIQMTQSPSSLSASVGDRVTITCGASENIYGALNWYQQKPGKAPKLLIYGATNLADGVPSRFSGSGSGTDFTLTISSLQPEDFATYYCQNVLNTPLTFGQGTKVEIK"
def aar(p,n): return 0.0 if len(p)!=len(n) else sum(a==b for a,b in zip(p,n))/len(n)
def cdrs(vh): return {k: vh[a-1:b] for k,(a,b) in POS.items()}

base = Path("results/task_013_c5_igdesign_cdr_redesign")
pools = []
# run_001 pools (AntiBMPNN)
for scope in ["hcdr3only","hcdr123"]:
    rows = list(csv.DictReader(open(base/"run_001_antibmpnn_matched/raw"/f"antibmpnn_{scope}_results.csv")))
    for i,r in enumerate(rows):
        c = cdrs(r["heavy_chain"])
        s = sum(aar(c[k],NATIVE[k]) for k in NATIVE)
        pools.append(("run_001", scope, f"ab_{scope}_s{i+1:03d}", r["heavy_chain"], s, i))
# run_002 pools (IgDesign): rebuild full VH from CDR edits
import ast
for scope in ["hcdr3","hcdr123"]:
    rows = list(csv.DictReader(open(base/"run_002_igdesign_reconstruction/raw"/f"{scope}_100.csv")))
    for i,r in enumerate(rows):
        vh = list(REF_VH)
        for k,col in [("HCDR1","hcdr1"),("HCDR2","hcdr2"),("HCDR3","hcdr3")]:
            if col in r:
                a,b = POS[k]
                vh[a-1:b] = r[col]
        vh = ''.join(vh)
        c = cdrs(vh)
        s = sum(aar(c[k],NATIVE[k]) for k in NATIVE)
        pools.append(("run_002", scope, f"ig_{scope}_s{i+1:03d}", vh, s, i))

# selection: per (run,scope) pool take top-2 distinct by (sum AAR, -index); global dedupe by VH != REF
sel = []
seen = set()
from collections import defaultdict
byp = defaultdict(list)
for run,scope,cid,vh,s,i in pools:
    byp[(run,scope)].append((s,-i,cid,vh))
for key,items in sorted(byp.items()):
    items.sort(reverse=True)
    taken = 0
    for s,ni,cid,vh in items:
        if taken >= (2 if key[0]=="run_002" else 1): break
        if vh == REF_VH or vh in seen: continue
        seen.add(vh); sel.append({"run":key[0],"pool":key[1],"candidate_id":cid,"vh":vh,"vl":REF_VL,"aar_sum":round(s,4)})
        taken += 1

# hard-constraint recheck on selected (mask confinement vs pool scope)
for c in sel:
    mask = set(range(97,112)) if c["pool"] in ("hcdr3only","hcdr3") else set(range(26,34))|set(range(51,59))|set(range(97,112))
    bad = [i+1 for i,(a,b) in enumerate(zip(c["vh"],REF_VH)) if a!=b and (i+1) not in mask]
    assert not bad, (c["candidate_id"], bad)
    assert c["vl"] == REF_VL
print(f"selected {len(sel)} candidates:")
for c in sel:
    print(" ", c["run"], c["pool"], c["candidate_id"], "aar_sum", c["aar_sum"])
json.dump(sel, open(base/"selected_candidates.json","w"), indent=1)
