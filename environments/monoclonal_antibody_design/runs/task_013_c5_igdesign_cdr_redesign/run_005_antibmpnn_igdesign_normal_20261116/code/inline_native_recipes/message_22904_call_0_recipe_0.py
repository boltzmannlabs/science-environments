import json, hashlib
S = "src/task_013_c5_igdesign_cdr_redesign/run_001_antibmpnn_matched/inputs/submitted_requests/boltz2"
sel = {c["candidate_id"]: c for c in json.load(open("results/task_013_c5_igdesign_cdr_redesign/selected_candidates.json"))}
REF_VH = "QVQLVQSGAEVKKPGASVKVSCKASGYIFSNYWIQWVRQAPGQGLEWMGEILPGSGSTEYTENFKDRVTMTRDTSTSTVYMELSSLRSEDTAVYYCARYFFGSSPNWYFDVWGQGTLVTVSS"
REF_VL = "DIQMTQSPSSLSASVGDRVTITCGASENIYGALNWYQQKPGKAPKLLIYGATNLADGVPSRFSGSGSGTDFTLTISSLQPEDFATYYCQNVLNTPLTFGQGTKVEIK"
want = {"native": REF_VH, **{k: sel[k]["vh"] for k in sel}}
want["ig_hcdr3_s031_deviation"] = "QVQLVQSGAEVKKPGASVKVSCKASGYIFSNYWIQWVRQAPGQGLEWMGEILPGSGSTEYTENFKDRVTMTRDTSTSTVYMELSSLRSEDTAVYYCARYFYGDSPSWYFDVWGQGTLVTVSS"
AA3 = {"ALA":"A","ARG":"R","ASN":"N","ASP":"D","CYS":"C","GLN":"Q","GLU":"E","GLY":"G","HIS":"H","ILE":"I","LEU":"L","LYS":"K","MET":"M","PHE":"F","PRO":"P","SER":"S","THR":"T","TRP":"W","TYR":"Y","VAL":"V"}
def pdb_seqs(p):
    ch = {}
    for line in open(p):
        if line.startswith("ATOM") and line[12:16].strip() == "CA":
            ch.setdefault(line[21], []).append(AA3.get(line[17:20], "X"))
    return {c: "".join(r) for c, r in ch.items()}
ok = True
for name, vh in want.items():
    p = f"{S}/{name}/boltz_pdb/1_model_0.pdb"
    seqs = pdb_seqs(p)
    ids = sorted(seqs, key=lambda c: -len(seqs[c]))
    heavy, light = seqs[ids[0]], seqs[ids[1]]
    m = (heavy == vh) and (light == REF_VL)
    ok &= m
    print(f"{name}: chains {ids} H{len(heavy)} L{len(light)} match={m} sha16={hashlib.sha256(heavy.encode()).hexdigest()[:16]}")
print("ALL IDENTITY CHECKS:", "PASS" if ok else "FAIL")
