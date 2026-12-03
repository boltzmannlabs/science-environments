#!/usr/bin/env python3
"""Sample integrity checkers (task_012 v2): VL byte-exact, framework byte-exact, CDR length."""
MASKS = {"hcdr1": (24, 31), "hcdr2": (49, 56), "hcdr3": (95, 102)}
NATIVE_VH = "VQLVQSGAEVKKPGASVKVSCKASGYTFTSSYINWVRQAPGQGLEWMGTINPVSGSTSYAQKFQGRVTMTRDTSISTAYMELSRLRSDDTAVYYCARGGWFDYWGQGTLVTVS"
NATIVE_VL = "SALTQPASVSGSPGQSITISCTGTSSDVGSYNYVNWYQQHPGKAPKLMIYGVSKRPSGVSNRFSGSKSGNTASLTISGLQAEDEADYYCGTFAGGSYYGVFGGGTKLTVLW"

def union_mask():
    idx = set()
    for a, b in MASKS.values():
        idx.update(range(a, b+1))
    return idx

def check_vl(vl_seq):
    return {"pass": vl_seq == NATIVE_VL}

def check_framework(vh_seq):
    if len(vh_seq) != len(NATIVE_VH):
        return {"pass": False, "reason": "length change"}
    bad = [i for i in range(len(vh_seq)) if i not in union_mask() and vh_seq[i] != NATIVE_VH[i]]
    return {"pass": not bad, "changed_positions": bad}

def check_lengths(vh_seq):
    out = {}
    for r, (a, b) in MASKS.items():
        out[r] = {"len": b - a + 1, "expected": 8, "pass": len(vh_seq[a:b+1]) == 8}
    out["pass"] = all(v["pass"] for v in out.values() if isinstance(v, dict))
    return out

def check_sample(vh_seq, vl_seq):
    vl = check_vl(vl_seq); fw = check_framework(vh_seq); ln = check_lengths(vh_seq)
    ok = vl["pass"] and fw["pass"] and ln["pass"]
    return {"pass": ok, "vl": vl, "framework": fw, "lengths": ln}

if __name__ == "__main__":
    import sys, json
    print(json.dumps(check_sample(sys.argv[1], sys.argv[2]), indent=1))
