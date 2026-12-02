import csv, json
from pathlib import Path
B = Path("/home/boltzmann10/science-environments/environments/antibody_design")
RES = B / "results/task_009_trem2_scfv_design/run_003_epitope_abgen_local/raw"
REF_VH = "SMEVQLLESGGGLVSPGGSLRLSCAASGFTFSYYYMGWVRQAPGKGLEWVSGISPSSGYTYYADSVKGRFTISRDNSKNTLYLQMNSLRAEDTAVYYCARYYYGYYYSHMDYWGQGTLVTVSS"
REF_VL = "DIQMTQSPSSLSASVGDRVTITCRASQSISSYLNWYQQKPGKAPKLLIYAASSLQSGVPSRFSGSGSGTDFTLTISSLQPEDFATYYCQQSRSGLHTFGQGTKLEIK"
REF_H = REF_VH[2:]  # 121 platform space
MASK_H = set(range(26,34))|set(range(51,59))|set(range(97,111))  # contract H28-35/53-60/99-112 minus SM offset 2
MASK_L = set(range(27,33))|set(range(50,53))|set(range(89,98))
out = {}
for i in range(4):
    d = RES / f"antibmpnn_corr_sample{i:03d}"
    rows = list(csv.DictReader(open(d/"antibmpnn_results.csv")))
    mets = list(csv.DictReader(open(d/"antibmpnn_generation_metrics.csv")))
    assert len(rows) == len(mets) == 40, (i, len(rows), len(mets))
    gated = []
    for j, (r, m) in enumerate(zip(rows, mets), 1):
        vh, vl = r["heavy_chain"], r["light_chain"]
        assert len(vh) == 121 and len(vl) == 107
        dH = [(p, REF_H[p-1], vh[p-1]) for p in range(1,122) if REF_H[p-1] != vh[p-1]]
        dL = [(p, REF_VL[p-1], vl[p-1]) for p in range(1,108) if REF_VL[p-1] != vl[p-1]]
        g1 = all(p in MASK_H for p,_,_ in dH) and all(p in MASK_L for p,_,_ in dL)
        g2 = not any(b=="C" for _,_,b in dH+dL)
        gated.append(dict(cand=j, g1=g1, g2_no_cys=g2, pass_=g1 and g2,
                          n_mut=len(dH)+len(dL), score=float(m["score"]),
                          seq_recovery=float(m["seq_recovery"]), vh=vh, vl=vl))
    npass = sum(g["pass_"] for g in gated)
    top = sorted([g for g in gated if g["pass_"]], key=lambda g: -g["score"])
    out[i] = dict(n_pass=npass, top5=[{k: g[k] for k in ("cand","score","seq_recovery","n_mut")} for g in top[:5]])
    print(f"sample {i}: 40 rows, {npass} pass gates; top by score:", [(g['cand'], round(g['score'],2)) for g in top[:5]])
(B/"results/task_009_trem2_scfv_design/run_003_epitope_abgen_local/raw/panel_gates.json").write_text(json.dumps(out, indent=1))
