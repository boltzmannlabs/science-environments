import json, os
S = "/home/boltzmann10/.sci/cache/scratch/gal3bp_run"
os.makedirs(S, exist_ok=True)
vh="QVQLVQSGAEVKKPGSSVKVSCRASGDSFSRKYGISWVRQAPGQGFEWMGTIMPIVGLTTSAQKFQGRVTITADKSTSTAHMELNSLTSEDTAIYYCARDEIIGARPHWFDSWGQGTLVTVS"
vl="EIVMTQSPAIMSVSPGKRATLSCRASQSVSSNLAWYQRKPGQAPRLLIYGSSTRATGIPARFSGSGSGTEFTLTISSLQSEDFAVYYCLQYYNWPRTFGQGTKVEI"
ag=open("/home/boltzmann10/.sci/cache/scratch/Q08380.fasta").read().split("\n",1)[1].replace("\n","")[18:]
def task(name, seqs):
    return [{"name":name,"sequences":[{"proteinChain":{"count":1,"sequence":s,"modifications":[]}} for s in seqs]}]
ref = task("ref", [vh,vl,ag])
json.dump(ref, open(f"{S}/ref.json","w"))
print("wrote", f"{S}/ref.json", "ag len", len(ag))