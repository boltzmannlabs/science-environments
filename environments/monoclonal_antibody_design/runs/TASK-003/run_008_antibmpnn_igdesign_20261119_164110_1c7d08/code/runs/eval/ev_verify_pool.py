#!/usr/bin/env python3
"""Verify all 48 cap-pool records have complete tasks.json + patched MSAs,
query rows match tasks.json sequences, antigen MSA byte-identical to stage0.
Prints pass/fail + counts only; details to ev_pool_verify.json."""
import json, os, hashlib, sys

BASE = "/home/boltzmann10/MONOCLONAL_SUBAGENT/task_003_pd1_framework_guided_cdr_design"
OUT = os.path.join(BASE, "runs", "EVAL")
MSA_SRC = os.path.join(BASE, "runs", "stage0", "prot_out", "stage0_fab_pd1", "msa")

pool = json.load(open(os.path.join(OUT, "ev_eval_pool.json")))["eval_pool"]
PD1 = "LDSPDRPWNPPTFSPALLVVTEGDNATFTCSFSNTSESFVLNWYRMSPSNQTDKLAAFPEDRSQPGQDCRFRVTQLPNGRDFHMSVVRARRNDSGTYLCGAISLAPKAQIKESLRAELRVTERRAE"

def first_seq(path):
    seq, inrec = [], False
    for line in open(path):
        if line.startswith(">"):
            if inrec: break
            inrec = True; continue
        if inrec: seq.append(line.strip())
    return "".join(seq)

def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 16), b""):
            h.update(chunk)
    return h.hexdigest()

fail, details = {}, {}
for cid in pool:
    d = os.path.join(OUT, "protenix", cid)
    errs = []
    tj = os.path.join(d, "tasks.json")
    if not os.path.isfile(tj):
        fail[cid] = ["missing tasks.json"]; continue
    tasks = json.load(open(tj))
    seqs = [c["proteinChain"]["sequence"] for c in tasks[0]["sequences"]]
    vh, vl, ag = seqs[0], seqs[1], seqs[2]
    if ag != PD1: errs.append("antigen seq mismatch")
    msa = os.path.join(d, "msa")
    for fi, chain_seq, tag in ((1, vh, "1"), (0, vl, "0"), (2, PD1, "2")):
        for fname in ("pairing.a3m", "non_pairing.a3m"):
            p = os.path.join(msa, f"{tag}_{fname}")
            if not os.path.isfile(p): errs.append(f"missing {tag}_{fname}"); continue
            q = first_seq(p)
            if q != chain_seq:
                errs.append(f"{tag}_{fname} query row != tasks seq (len {len(q)} vs {len(chain_seq)})")
    # antigen msa byte-identity
    for fname in ("pairing.a3m", "non_pairing.a3m"):
        p = os.path.join(msa, f"2_{fname}")
        if os.path.isfile(p) and sha(p) != sha(os.path.join(MSA_SRC, "2", fname)):
            errs.append(f"2_{fname} not byte-identical to stage0")
    # paths inside tasks.json point inside this record dir
    for c in tasks[0]["sequences"]:
        for k in ("pairedMsaPath", "unpairedMsaPath"):
            if not os.path.isfile(c["proteinChain"][k]):
                errs.append(f"tasks.json path missing: {c['proteinChain'][k]}")
    details[cid] = {"vh_len": len(vh), "vl_len": len(vl), "errs": errs}
    if errs: fail[cid] = errs

json.dump({"n_pool": len(pool), "n_ok": len(pool) - len(fail), "n_fail": len(fail),
           "failures": fail, "details": details},
          open(os.path.join(OUT, "ev_pool_verify.json"), "w"), indent=1)
print(f"pool={len(pool)} ok={len(pool)-len(fail)} fail={len(fail)}")
if fail:
    print(json.dumps(fail, indent=1)[:2000])
    sys.exit(1)
print("ALL RECORDS VERIFIED")
