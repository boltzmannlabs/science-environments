import csv, json
rows=list(csv.DictReader(open("antibmpnn_results.csv")))
print("n designs:", len(rows))
fa="antibmpnn_artifacts/model_output/seqs/6af89b4ed29658acc304eef4_AntiBMPNN - 20261114-173302Z - f10b85|antibmpnn_020|N-0.0|T-0.1.fa"
txt=open(fa).read().split(">")
wt_vh="QVQLVQSGAEVKKPGSSVKVSCRASGDSFSRKYGISWVRQAPGQGFEWMGTIMPIVGLTTSAQKFQGRVTITADKSTSTAHMELNSLTSEDTAIYYCARDEIIGARPHWFDSWGQGTLVTVS"
wt_vl="EIVMTQSPAIMSVSPGKRATLSCRASQSVSSNLAWYQRKPGQAPRLLIYGSSTRATGIPARFSGSGSGTEFTLTISSLQSEDFAVYYCLQYYNWPRTFGQGTKVEI"
met=list(csv.DictReader(open("antibmpnn_generation_metrics.csv")))
designs=[]
for r in met:
    s=int(r["sample"])
    rec=next(x for x in txt if x.startswith(f"T=0.1, sample={s},"))
    lines=[l for l in rec.splitlines() if l and not l.startswith("T=")]
    vh=lines[0]; vl=lines[1]
    # CDR windows (1-based, from ANARCI map)
    def muts(wt, seq):
        return [(i+1, wt[i], seq[i]) for i in range(min(len(wt),len(seq))) if wt[i]!=seq[i]]
    designs.append({
      "candidate": f"G3BPD-{s:02d}",
      "sample": s,
      "score": float(r["score"]),
      "global_score": float(r["global_score"]),
      "seq_recovery": float(r["seq_recovery"]),
      "vh": vh, "vl": vl,
      "vh_cdr_mutations": muts(wt_vh, vh),
      "vl_cdr_mutations": muts(wt_vl, vl),
    })
designs.sort(key=lambda d: d["score"])
json.dump(designs, open("candidate_designs.json","w"), indent=2)
for d in designs[:8]:
    print(d["candidate"], "score=%.4f"%d["score"], "rec=%.2f"%d["seq_recovery"],
          "VHmut:", ",".join(f"{a}{p}{b}" for p,a,b in d["vh_cdr_mutations"])[:80],
          "| VLmut:", ",".join(f"{a}{p}{b}" for p,a,b in d["vl_cdr_mutations"])[:60])
print("unique VH:", len({d['vh'] for d in designs}), "unique VL:", len({d['vl'] for d in designs}))
print("unique pairs:", len({(d['vh'],d['vl']) for d in designs}))
