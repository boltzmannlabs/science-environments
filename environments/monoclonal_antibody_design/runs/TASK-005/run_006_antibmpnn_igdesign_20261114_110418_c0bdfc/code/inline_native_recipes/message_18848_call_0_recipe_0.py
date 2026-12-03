import json, re
fa="antibmpnn_artifacts/model_output/seqs/6af89b4ed29658acc304eef4_AntiBMPNN - 20261114-173302Z - f10b85|antibmpnn_020|N-0.0|T-0.1.fa"
wt_vh="QVQLVQSGAEVKKPGSSVKVSCRASGDSFSRKYGISWVRQAPGQGFEWMGTIMPIVGLTTSAQKFQGRVTITADKSTSTAHMELNSLTSEDTAIYYCARDEIIGARPHWFDSWGQGTLVTVS"
wt_vl="EIVMTQSPAIMSVSPGKRATLSCRASQSVSSNLAWYQRKPGQAPRLLIYGSSTRATGIPARFSGSGSGTEFTLTISSLQSEDFAVYYCLQYYNWPRTFGQGTKVEI"
designs=[]
for line in open(fa):
    m=re.match(r">T=0\.1, sample=(\d+), score=([\d.]+), global_score=([\d.]+), seq_recovery=([\d.]+)", line)
    if not m: continue
    s=int(m.group(1))
    seqs=next(open(fa)).read if False else None
# two-pass: parse lines list
lines=open(fa).read().splitlines()
for i,line in enumerate(lines):
    m=re.match(r">T=0\.1, sample=(\d+), score=([\d.]+), global_score=([\d.]+), seq_recovery=([\d.]+)", line)
    if not m: continue
    s=int(m.group(1))
    seq_line=lines[i+1]
    vh, vl = seq_line.split("/")
    def muts(wt, seq):
        return [(p, wt[p-1], seq[p-1]) for p in range(1, min(len(wt),len(seq))+1) if wt[p-1]!=seq[p-1]]
    designs.append({"candidate": f"G3BPD-{s:02d}", "sample": s,
        "score": float(m.group(2)), "global_score": float(m.group(3)),
        "seq_recovery": float(m.group(4)), "vh": vh, "vl": vl,
        "vh_mutations": muts(wt_vh, vh), "vl_mutations": muts(wt_vl, vl)})
designs.sort(key=lambda d: d["score"])
json.dump(designs, open("candidate_designs.json","w"), indent=2)
print("n:", len(designs), "unique pairs:", len({(d['vh'],d['vl']) for d in designs}))
for d in designs:
    print(f"{d['candidate']} score={d['score']:.4f} rec={d['seq_recovery']:.2f} VH {len(d['vh_mutations'])}mut VL {len(d['vl_mutations'])}mut")
