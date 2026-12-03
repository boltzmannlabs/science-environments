import glob, os
os.chdir("/home/boltzmann10/.sci/cache/scratch/gal3bp_msa")
vh="QVQLVQSGAEVKKPGSSVKVSCRASGDSFSRKYGISWVRQAPGQGFEWMGTIMPIVGLTTSAQKFQGRVTITADKSTSTAHMELNSLTSEDTAIYYCARDEIIGARPHWFDSWGQGTLVTVS"
vl="EIVMTQSPAIMSVSPGKRATLSCRASQSVSSNLAWYQRKPGQAPRLLIYGSSTRATGIPARFSGSGSGTEFTLTISSLQSEDFAVYYCLQYYNWPRTFGQGTKVEI"
ag="VNDGDMRLADGGATNQGRVEIFYRGQWGTV"
def query_of(path):
    with open(path) as f:
        f.readline(); s=f.readline().strip()
    return s.replace("-","")
for p in sorted(glob.glob("*.a3m")):
    q=query_of(p)
    tag = "VH" if q==vh else ("VL" if q==vl else ("AG-head" if ag.startswith(q[:20]) else f"?({q[:15]}...)"))
    n = sum(1 for i,l in enumerate(open(p)) if i>0 and l.startswith(">"))
    print(f"{p:50s} query={tag:10s} rows={n}")
