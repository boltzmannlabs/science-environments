import json, hashlib
S = "src/task_013_c5_igdesign_cdr_redesign/run_001_antibmpnn_matched/inputs/submitted_requests/boltz2"
sel = {c["candidate_id"]: c for c in json.load(open("results/task_013_c5_igdesign_cdr_redesign/selected_candidates.json"))}
AA3 = {"ALA":"A","ARG":"R","ASN":"N","ASP":"D","CYS":"C","GLN":"Q","GLU":"E","GLY":"G","HIS":"H","ILE":"I","LEU":"L","LYS":"K","MET":"M","PHE":"F","PRO":"P","SER":"S","THR":"T","TRP":"W","TYR":"Y","VAL":"V"}
def heavy(p):
    ch = {}
    for line in open(p):
        if line.startswith("ATOM") and line[12:16].strip() == "CA":
            ch.setdefault(line[21], []).append(AA3.get(line[17:20], "X"))
    seqs = {c: "".join(r) for c, r in ch.items()}
    ids = sorted(seqs, key=lambda c: -len(seqs[c]))
    return seqs[ids[0]], seqs[ids[1]]
dev_vh, dev_vl = heavy(f"{S}/ig_hcdr3_s031_deviation/boltz_pdb/1_model_0.pdb")
intended = sel["ig_hcdr3_s031"]["vh"]
diffs = [{"position_0based": i, "deviation": dev_vh[i], "intended": intended[i]} for i in range(122) if dev_vh[i] != intended[i]]
rec = {"job": "ig_hcdr3_s031 original submission (doc 6afb3cd1ef7b50fcff15bed4, task-structurepred-boltz2ckxxq)",
       "status": "EXCLUDED deviation — input transcription error",
       "corrected_by": "doc 6afb4636c3dde753301b1c12 (task-structurepred-boltz2tvxfl), verified sha16 e0d9bae97362845b",
       "deviation_vh_sha256": hashlib.sha256(dev_vh.encode()).hexdigest(),
       "intended_vh_sha256": hashlib.sha256(intended.encode()).hexdigest(),
       "vl_matches_reference": dev_vl == sel["ig_hcdr3_s031"]["vl"],
       "vh_diffs_vs_intended": diffs}
json.dump(rec, open(f"{S}/ig_hcdr3_s031_deviation/excluded_deviation_record.json", "w"), indent=1)
print(json.dumps(rec, indent=1))
