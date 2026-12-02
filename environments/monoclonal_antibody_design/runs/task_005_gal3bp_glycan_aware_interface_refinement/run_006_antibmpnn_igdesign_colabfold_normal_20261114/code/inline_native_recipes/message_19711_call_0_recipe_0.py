import json
d=json.load(open("/home/boltzmann10/.sci/cache/scratch/gal3bp_run/igdesign_run002_candidates.json"))
cands=d["candidates"]
# per-region CE losses: rank by mean of the three region losses (recompute from CSV rows)
import csv
rows=list(csv.DictReader(open("/home/boltzmann10/.sci/cache/scratch/gal3bp_run/igdesign_run002_results.csv")))
VH="QVQLVQSGAEVKKPGSSVKVSCRASGDSFSRKYGISWVRQAPGQGFEWMGTIMPIVGLTTSAQKFQGRVTITADKSTSTAHMELNSLTSEDTAIYYCARDEIIGARPHWFDSWGQGTLVTVS"
MASK=set(range(24,34))|set(range(50,59))|set(range(96,112))
seen=set(); scored=[]
for r in rows:
    h1,h2,h3=r["hcdr1"],r["hcdr2"],r["hcdr3"]
    cand=list(VH)
    for i,p in enumerate(range(24,24+len(h1))): cand[p]=h1[i]
    for i,p in enumerate(range(50,50+len(h2))): cand[p]=h2[i]
    for i,p in enumerate(range(96,96+len(h3))): cand[p]=h3[i]
    cand="".join(cand)
    edits=[i for i in range(122) if cand[i]!=VH[i]]
    if len(cand)!=122 or any(i not in MASK for i in edits) or any(cand[i]=="C" for i in edits): continue
    if cand in seen: continue
    seen.add(cand)
    L=[float(r["ce_loss_independent_hcdr1"]),float(r["ce_loss_independent_hcdr2"]),float(r["ce_loss_independent_hcdr3"])]
    scored.append((sum(L)/3, max(L), cand, h1,h2,h3, L))
scored.sort()
out=[]
for i,(mean,mx,cand,h1,h2,h3,L) in enumerate(scored,1):
    cdr=cand[24:34]+cand[50:59]+cand[96:112]; ref=VH[24:34]+VH[50:59]+VH[96:112]
    liab_new=[m for m in ("NG","NS","NT","DG","DS","DT") if m in cdr and m not in ref]
    out.append({"candidate":f"G3I-{i:02d}","vh":cand,"vl":"EIVMTQSPAIMSVSPGKRATLSCRASQSVSSNLAWYQRKPGQAPRLLIYGSSTRATGIPARFSGSGSGTEFTLTISSLQSEDFAVYYCLQYYNWPRTFGQGTKVEI",
      "h1":h1,"h2":h2,"h3":h3,"n_edits":sum(1 for j in range(122) if cand[j]!=VH[j]),
      "ce_mean":round(mean,4),"ce_max":round(mx,4),"ce_regions":[round(x,4) for x in L],
      "edits":[{"pos1":j+1,"from":VH[j],"to":cand[j]} for j in range(122) if cand[j]!=VH[j]],
      "liab_new":liab_new,"liab_inherited":[m for m in ("NG","NS","NT","DG","DS","DT") if m in cdr and m in ref]})
json.dump({"n_samples":100,"n_unique_pass":len(out),"n_rejected":3+0,"candidates":out},
          open("/home/boltzmann10/.sci/cache/scratch/gal3bp_run/igdesign_run002_candidates.json","w"),indent=1)
print(f"ranked {len(out)} candidates by mean region CE loss")
for c in out[:5]: print(f"  {c['candidate']} ce_mean={c['ce_mean']} ce_max={c['ce_max']} edits={c['n_edits']} h3={c['h3']}")
