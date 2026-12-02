import json, os, csv
BASE = "/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design"
RES = os.path.join(BASE, "results", "task_015_il36r_igdesign_cdr_redesign")
OUT = "/home/boltzmann10/.sci/cache/scratch/boltz2_panel"
os.makedirs(OUT, exist_ok=True)

def read_fasta(p):
    recs, hdr = {}, None
    for line in open(p):
        line = line.strip()
        if not line: continue
        if line.startswith(">"): hdr = line[1:]
        elif hdr: recs[hdr] = line; hdr = None
    return recs

panel = {}
for run in ["20261112_igdesign_hcdr3", "20261112_igdesign_hcdr123"]:
    recs = read_fasta(os.path.join(RES, run, "sequences.fasta"))
    vh = {h.split("|")[0]: s for h, s in recs.items() if "chain=heavy" in h}
    vl = {h.split("|")[0]: s for h, s in recs.items() if "chain=light" in h}
    short = list(csv.DictReader(open(os.path.join(RES, run, "shortlist.csv"))))
    top3 = [r for r in short if r["rank"] in ("1", "2", "3")]
    panel["reference_VL"] = vl["reference"]
    for r in top3:
        cid = r["candidate_id"]
        panel[cid] = vh[cid]
# reference VH (identical string from either run's fasta)
panel["reference_VH"] = read_fasta(os.path.join(RES, "20261112_igdesign_hcdr3", "sequences.fasta"))["reference|chain=heavy|scope=hcdr3"]

json.dump(panel, open(os.path.join(OUT, "panel.json"), "w"), indent=2)
for k, v in panel.items():
    print(f"{k:40s} {len(v):4d} aa  {v[:20]}...{v[-10:]}")
