import json
d=json.load(open("ref.json"))
vh="QVQLVQSGAEVKKPGSSVKVSCRASGDSFSRKYGISWVRQAPGQGFEWMGTIMPIVGLTTSAQKFQGRVTITADKSTSTAHMELNSLTSEDTAIYYCARDEIIGARPHWFDSWGQGTLVTVS"
vl="EIVMTQSPAIMSVSPGKRATLSCRASQSVSSNLAWYQRKPGQAPRLLIYGSSTRATGIPARFSGSGSGTEFTLTISSLQSEDFAVYYCLQYYNWPRTFGQGTKVEI"
seqs=d[0]["sequences"]
order=[]
for i,s in enumerate(seqs):
    q=s["proteinChain"]["sequence"]
    tag = "VH" if q==vh else ("VL" if q==vl else "AG")
    order.append(tag)
    # MSA subdirs are sorted alphabetically by sequence: figure out which msa/N.a3m belongs to whom
for i,tag in enumerate(order): print("task seq",i,tag)
# map a3m to chain by query
for i in range(3):
    with open(f"msa_ref/ref/msa/{i}.a3m") as f:
        f.readline(); q=f.readline().strip().replace("-","")
    tag = "VH" if q==vh else ("VL" if q==vl else "AG")
    n=sum(1 for j,l in enumerate(open(f"msa_ref/ref/msa/{i}.a3m")) if j>0 and l.startswith(">"))
    print(f"msa/{i}.a3m -> {tag}, rows={n}")
import os
base=os.path.abspath("msa_ref/ref/msa")
for i,s in enumerate(d[0]["sequences"]):
    q=s["proteinChain"]["sequence"]
    tag = "VH" if q==vh else ("VL" if q==vl else "AG")
    for j in range(3):
        with open(f"{base}/{j}.a3m") as f:
            f.readline(); qq=f.readline().strip().replace("-","")
        if qq==q:
            s["proteinChain"]["unpairedMsaPath"]=f"{base}/{j}.a3m"
            print("assigned", tag, "->", j)
json.dump(d, open("ref_msa.json","w"))
print("wrote ref_msa.json")
