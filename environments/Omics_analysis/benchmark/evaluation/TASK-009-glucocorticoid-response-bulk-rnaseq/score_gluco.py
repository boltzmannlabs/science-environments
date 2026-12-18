"""Single task-9 score: mean of 7 equal-weight items (3 plausibility/consistency + 4 paper-reference).
Usage: python3 -I score_gluco.py MONO.csv MACRO.csv COMPARISON.csv METADATA.csv SUMMARY.json PAPER_REF.csv OUT.json
PAPER_REF.csv = benchmark/paper_supp_dataset1_TA_effect.csv (needs feature_id + Mo/Mf-DMSO_vs_TA columns)."""
import sys, json, os, subprocess, tempfile, numpy as np
mono,macro,comp,meta,summ,ref,out=sys.argv[1:8]
here=os.path.dirname(os.path.abspath(__file__)); t=tempfile.mkdtemp()
subprocess.run([sys.executable,"-I",f"{here}/compare_gluco.py",mono,macro,comp,meta,summ,f"{t}/a.json"],check=True,capture_output=True)
subprocess.run([sys.executable,"-I",f"{here}/compare_gluco_ref.py",mono,macro,ref,f"{t}/b.json"],check=True,capture_output=True)
a=json.load(open(f"{t}/a.json")); b=json.load(open(f"{t}/b.json"))
items={**a["items"],**b["items"]}; v=list(items.values())
sens=[float(np.average(v,weights=[2 if j==i else 1 for j in range(len(v))])) for i in range(len(v))]
res={"task":"glucocorticoid_response_bulk_rnaseq","score":round(float(np.mean(v)),3),"sensitivity_range":[round(min(sens),3),round(max(sens),3)],
 "items":{k:round(x,3) for k,x in items.items()},"plausibility_and_consistency":a,"paper_reference":b,
 "note":"Equal-weight mean of 7 items; no pass/fail; reference is a noisy published analysis, not truth."}
json.dump(res,open(out,"w"),indent=2); print(res["score"],res["sensitivity_range"])
