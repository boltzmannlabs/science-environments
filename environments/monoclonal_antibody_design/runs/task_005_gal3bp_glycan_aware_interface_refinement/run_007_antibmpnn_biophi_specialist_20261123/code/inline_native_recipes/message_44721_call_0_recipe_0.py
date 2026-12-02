import json, csv
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
# Netsolp CSV: Sequences column (VH and VL per arm; use ':':joined VH:VL? Contract says single Sequences column -> one row per chain sequence)
sq = json.load(open(ROOT/"raw/seqq_v3/seq_quality.json"))
rows = [["Sequences"]]
for arm in [a for a in sq if a != "_meta"]:
    pass
# get sequences from arms build (chains A/B)
AA3={'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
man = json.load(open(ROOT/"raw/arms/build_manifest_v2.json"))
seqs = {}
for arm in man["arms"]:
    ch = {}
    for l in open(ROOT/f"raw/arms/{man['arms'][arm]['file']}"):
        if l.startswith("ATOM") and l[21] in "AB":
            ch.setdefault(l[21], {})[int(l[22:26])] = l[17:20].strip()
    seqs[arm] = {"VH": "".join(AA3[ch["A"][i]] for i in sorted(ch["A"])), "VL": "".join(AA3[ch["B"][i]] for i in sorted(ch["B"]))}
with open(ROOT/"raw/seqq_v3/netsolp_input.csv","w",newline="") as f:
    w = csv.writer(f); w.writerow(["Sequences"])
    for arm, s in seqs.items():
        w.writerow([s["VH"]]); w.writerow([s["VL"]])
json.dump(seqs, open(ROOT/"raw/seqq_v3/arm_sequences.json","w"), indent=1)
print("netsolp CSV rows:", 2*len(seqs))