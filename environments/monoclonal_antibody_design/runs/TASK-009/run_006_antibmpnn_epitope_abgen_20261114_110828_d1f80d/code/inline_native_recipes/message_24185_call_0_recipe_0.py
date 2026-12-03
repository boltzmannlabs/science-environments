# establish sample-1 ranking (established rule: score asc, tie seq_recovery desc, dedupe) after cand30
import csv
from pathlib import Path
B = Path("/home/boltzmann10/science-environments/environments/antibody_design")
AA={'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
seqs={}; seen=set()
for ln in open(B/"src/task_009_trem2_scfv_design/run_002_epitope_abgen/inputs/trem2_antibody_HL.pdb"):
    if ln.startswith("ATOM") and ln[12:16].strip()=="CA":
        k=(ln[21],int(ln[22:26]))
        if k in seen: continue
        seen.add(k); seqs.setdefault(ln[21],[]).append(AA[ln[17:20].strip()])
H="".join(seqs["H"])[2:]; L="".join(seqs["L"])
MH=set(range(26,34))|set(range(51,59))|set(range(97,111)); ML=set(range(27,33))|set(range(50,53))|set(range(89,98))
d = B/"results/task_009_trem2_scfv_design/run_003_epitope_abgen_local/raw/antibmpnn_corr_sample001"
rows=list(csv.DictReader(open(d/"antibmpnn_results.csv"))); mets=list(csv.DictReader(open(d/"antibmpnn_generation_metrics.csv")))
g=[]
for j,(r,m) in enumerate(zip(rows,mets),1):
    vh,vl=r["heavy_chain"],r["light_chain"]
    dH=[p for p in range(1,122) if H[p-1]!=vh[p-1]]; dL=[p for p in range(1,108) if L[p-1]!=vl[p-1]]
    if all(p in MH for p in dH) and all(p in ML for p in dL) and not any((vh[p-1]=="C" and H[p-1]!="C") for p in dH) and not any((vl[p-1]=="C" and L[p-1]!="C") for p in dL):
        g.append((float(m["score"]), -float(m["seq_recovery"]), j, vh, vl))
g.sort()
print("ranked top6 (score, -sr, cand):", [(round(a,3), round(b,3), c) for a,b,c,_,_ in g[:6]])
import hashlib, json
sc,g_sr,cand,vh,vl = g[1]  # next after cand30
scfv = "SM"+vh+"GGGGSGGGGSGGGGS"+vl
print(f"replacement: sample1 cand{cand} score {sc:.3f} sr {-g_sr:.3f} len {len(scfv)} sha {hashlib.sha256(scfv.encode()).hexdigest()[:16]}")
top = json.loads((B/"results/task_009_trem2_scfv_design/run_003_epitope_abgen_local/raw/top_per_backbone.json").read_text())
top["selected"]["s1"] = dict(sample=1, cand=cand, score=sc, seq_recovery=-g_sr,
    n_muts_H=sum(1 for p in range(1,122) if H[p-1]!=vh[p-1]), n_muts_L=sum(1 for p in range(1,108) if L[p-1]!=vl[p-1]),
    scfv_245=scfv, scfv_sha256=hashlib.sha256(scfv.encode()).hexdigest(),
    note="replacement for s1_cand30: that submission was ACCEPTED but its docId was lost to a local crash before receipt capture; recorded outcome_unknown, NOT resubmitted; this is the next-best distinct candidate by the established rule")
top["lost_receipt"] = dict(name="s1_cand30", experiment="task009_trem2_corrEpitope_s1_cand30_boltz2",
    status="accepted at platform (HTTP 200 from /api/submit-job); docId lost pre-capture; outcome_unknown; do not resubmit same payload",
    scfv_sha256="93877f5d964356b7")
(B/"results/task_009_trem2_scfv_design/run_003_epitope_abgen_local/raw/top_per_backbone.json").write_text(json.dumps(top, indent=1))
print("top_per_backbone.json updated")
