import csv, json, os

ROOT = "/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_014_fxi_igdesign_cdr_redesign"
fxi = os.path.join(ROOT, "fxi_results")

# Parse FASTA into id -> (chain, scope, seq)
seqs = {}
sid = None
for line in open(os.path.join(fxi, "designed_sequences.fasta")):
    line = line.strip()
    if line.startswith(">"):
        sid = line[1:]
    elif line:
        seqs[sid] = line

# reference VH/VL
ref_vh = seqs["reference|chain=heavy|scope=hcdr3"]
ref_vl = seqs["reference|chain=light|scope=hcdr3"]

# top 5 per scope from shortlist
short = list(csv.DictReader(open(os.path.join(fxi, "shortlist.csv"))))
jobs = [{"id": "reference", "scope": "reference", "vh": ref_vh, "vl": ref_vl, "ce_loss": None}]
for scope in ["hcdr3", "hcdr123"]:
    rows = [r for r in short if r["scope"] == scope][:5]
    for r in rows:
        cid = r["candidate_id"]
        vh = seqs[f"{cid}|chain=heavy|scope={scope}"]
        vl = seqs[f"{cid}|chain=light|scope={scope}"]
        # sanity: VL must equal native VL; VH differs only in CDRs
        assert vl == ref_vl, f"{cid} VL mismatch"
        assert len(vh) == len(ref_vh), f"{cid} VH length mismatch"
        jobs.append({"id": cid, "scope": scope, "vh": vh, "vl": vl, "ce_loss": float(r["ce_loss"])})

print(f"{len(jobs)} jobs prepared")
for j in jobs:
    diff = sum(a != b for a, b in zip(j["vh"], ref_vh))
    print(f"  {j['id']:28s} scope={j['scope']:8s} VH {len(j['vh'])}aa, {diff} pos differ from ref")

with open(os.path.join(ROOT, "boltz2_scrmsd_jobs.json"), "w") as f:
    json.dump(jobs, f, indent=2)
print("saved boltz2_scrmsd_jobs.json")