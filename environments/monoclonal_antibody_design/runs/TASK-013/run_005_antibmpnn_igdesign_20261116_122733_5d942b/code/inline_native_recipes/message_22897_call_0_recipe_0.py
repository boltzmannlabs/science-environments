import json, hashlib, os, re
S = "src/task_013_c5_igdesign_cdr_redesign/run_001_antibmpnn_matched/inputs/submitted_requests/boltz2"
sel = {c["candidate_id"]: c for c in json.load(open("results/task_013_c5_igdesign_cdr_redesign/selected_candidates.json"))}
REF_VH = "QVQLVQSGAEVKKPGASVKVSCKASGYIFSNYWIQWVRQAPGQGLEWMGEILPGSGSTEYTENFKDRVTMTRDTSTSTVYMELSSLRSEDTAVYYCARYFFGSSPNWYFDVWGQGTLVTVSS"
REF_VL = "DIQMTQSPSSLSASVGDRVTITCGASENIYGALNWYQQKPGKAPKLLIYGATNLADGVPSRFSGSGSGTDFTLTISSLQPEDFATYYCQNVLNTPLTFGQGTKVEIK"
want = {"native": REF_VH, **{k: sel[k]["vh"] for k in sel}}
# deviation job must NOT match any intended candidate
want["ig_hcdr3_s031_deviation"] = "QVQLVQSGAEVKKPGASVKVSCKASGYIFSNYWIQWVRQAPGQGLEWMGEILPGSGSTEYTENFKDRVTMTRDTSTSTVYMELSSLRSEDTAVYYCARYFYGDSPSWYFDVWGQGTLVTVSS"

def pdb_seqs(p):
    ch = {}
    for line in open(p):
        if line.startswith("SEQRES"):
            ch.setdefault(line[11], []).append(line[19:].split())
    return {c: "".join(r) for c, r in ch.items()}

ok = True
for name, vh in want.items():
    p = f"{S}/{name}/boltz_pdb/1_model_0.pdb"
    seqs = pdb_seqs(p)
    got = list(seqs.values())
    ids = sorted(seqs, key=lambda c: -len(seqs[c]))
    heavy = seqs[ids[0]]; light = seqs[ids[1]]
    m = (heavy == vh) and (light == REF_VL)
    ok &= m
    print(f"{name}: chains {ids} H{len(heavy)} L{len(light)} match={m} vh_sha16={hashlib.sha256(heavy.encode()).hexdigest()[:16]}")
print("ALL IDENTITY CHECKS:", "PASS" if ok else "FAIL")
