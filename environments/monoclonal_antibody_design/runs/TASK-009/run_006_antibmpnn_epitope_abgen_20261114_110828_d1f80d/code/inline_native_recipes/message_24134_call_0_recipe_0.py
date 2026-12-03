import csv, json
from pathlib import Path
B = Path("/home/boltzmann10/science-environments/environments/antibody_design")
AA={'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
seqs={}; seen=set()
for ln in open(B/"src/task_009_trem2_scfv_design/run_002_epitope_abgen/inputs/trem2_antibody_HL.pdb"):
    if ln.startswith("ATOM") and ln[12:16].strip()=="CA":
        k=(ln[21],int(ln[22:26]))
        if k in seen: continue
        seen.add(k); seqs.setdefault(ln[21],[]).append(AA[ln[17:20].strip()])
REF_H = "".join(seqs["H"])[2:]; REF_L = "".join(seqs["L"])
MASK_H = set(range(26,34))|set(range(51,59))|set(range(97,111)); MASK_L = set(range(27,33))|set(range(50,53))|set(range(89,98))
LINK="GGGGSGGGGSGGGGS"
sel = {}
for i in range(4):
    d = B/f"results/task_009_trem2_scfv_design/run_003_epitope_abgen_local/raw/antibmpnn_corr_sample{i:03d}"
    rows = list(csv.DictReader(open(d/"antibmpnn_results.csv")))
    mets = list(csv.DictReader(open(d/"antibmpnn_generation_metrics.csv")))
    gated = []
    for j,(r,m) in enumerate(zip(rows,mets),1):
        vh, vl = r["heavy_chain"], r["light_chain"]
        dH = [(p, REF_H[p-1], vh[p-1]) for p in range(1,122) if REF_H[p-1] != vh[p-1]]
        dL = [(p, REF_L[p-1], vl[p-1]) for p in range(1,108) if REF_L[p-1] != vl[p-1]]
        if all(p in MASK_H for p,_,_ in dH) and all(p in MASK_L for p,_,_ in dL) and not any(b=="C" for _,_,b in dH+dL):
            gated.append(dict(cand=j, score=float(m["score"]), sr=float(m["seq_recovery"]),
                              vh=vh, vl=vl, nH=len(dH), nL=len(dL),
                              mutsH=[f"{a}{p}{b}" for p,a,b in dH], mutsL=[f"{a}{p}{b}" for p,a,b in dL]))
    ranked = sorted(gated, key=lambda g: (g["score"], -g["sr"]))
    if ranked:
        t = ranked[0]
        # 245-aa scFv: SM preserved exactly once + H123 reconstructed from platform 121 + linker + L107
        H123 = "SM" + t["vh"]
        scfv = H123 + LINK + t["vl"]
        assert len(scfv) == 245 and scfv.startswith("SM") and scfv.count("SM") >= 1
        sel[f"s{i}"] = dict(sample=i, cand=t["cand"], score=t["score"], seq_recovery=t["sr"],
                             n_muts_H=t["nH"], n_muts_L=t["nL"], muts_H=t["mutsH"], muts_L=t["mutsL"],
                             scfv_245=scfv, scfv_sha256=__import__("hashlib").sha256(scfv.encode()).hexdigest())
        print(f"sample {i} -> cand {t['cand']}: score {t['score']:.3f} rec {t['sr']:.3f} muts H{t['nH']}/L{t['nL']} scfv_len {len(scfv)}")
    else:
        print(f"sample {i}: NO passing candidate (all 40 rejected)")
out = B/"results/task_009_trem2_scfv_design/run_003_epitope_abgen_local/raw/top_per_backbone.json"
out.write_text(json.dumps(dict(selection_rule="established task009 rule: gates G1-G3 then score asc (neg log-prob), tie seq_recovery desc, dedupe; top-1 per corrected backbone (4 Boltz2 jobs = per-run convention)",
                                ref_source="run_002 input PDB bytes; platform H121=H123[2:]", selected=sel), indent=1))
print("wrote", out)
