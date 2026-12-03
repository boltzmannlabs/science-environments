#!/usr/bin/env python3
"""W1.1 prep: build fixed_pos.jsonl for AntiBMPNN fixed-framework CDR redesign.

Frozen mask (coordinator, W1.0 adjudication; DO NOT change boundaries):
  EDITABLE (50 pos, scFv chain-A numbering 1-242):
    VH CDR1 26-33, VH CDR2 51-58, VH CDR3 97-109,
    VL CDR1 162-167, VL CDR2 185-190, VL CDR3 224-232
  FIXED = remaining 192 positions (framework + linker 121-135).
Convention: 1-based ints per make_fixed_positions_dict.py / tied_featurize
(fixed_position_mask[np.array(fixed_pos_list)-1] = 0.0).
"""
import json
import os
import sys

EDITABLE = {}
for a, b, name in [(26, 33, "VH_CDR1"), (51, 58, "VH_CDR2"), (97, 109, "VH_CDR3"),
                   (162, 167, "VL_CDR1"), (185, 190, "VL_CDR2"), (224, 232, "VL_CDR3")]:
    EDITABLE[name] = list(range(a, b + 1))

editable_all = sorted(p for v in EDITABLE.values() for p in v)
fixed_all = sorted(set(range(1, 243)) - set(editable_all))

# sanity: lengths must match Germinal cdr_lengths 8/8/13/6/6/9; H5 diffs inside mask
expected = {"VH_CDR1": 8, "VH_CDR2": 8, "VH_CDR3": 13, "VL_CDR1": 6, "VL_CDR2": 6, "VL_CDR3": 9}
for k, v in expected.items():
    assert len(EDITABLE[k]) == v, (k, len(EDITABLE[k]))
assert len(editable_all) == 50 and len(fixed_all) == 192
h5_vh = [1, 2, 26, 27, 28, 30, 32, 52, 53, 54, 57, 98, 99, 100, 101, 102, 103, 105, 106, 107, 108, 118, 119, 120]
h5_vl = [1, 2, 30, 31, 32, 50, 51, 52, 89, 90, 91, 92, 94, 95, 96]  # VL-local -> +135 scFv offset
for p in h5_vh:
    assert p in editable_all or p in (118, 119, 120) or p in (1, 2), f"H5 VH diff {p} outside internal CDR mask"
for p in h5_vl:
    scfv = p + 135
    assert scfv in editable_all or p in (1, 2), f"H5 VL diff {p} (scFv {scfv}) outside internal CDR mask"

out = "/home/boltzmann10/MONOCLONAL_SUBAGENT/task_002_pdl1_epitope_targeted_scfv_design/generation/fixed_pos.jsonl"
with open(out, "w") as f:
    f.write(json.dumps({"task002_scfv": {"A": fixed_all}}) + "\n")

# verify round-trip and write mask definition artifact
with open(out) as f:
    d = json.loads(f.readline())
assert d["task002_scfv"]["A"] == fixed_all and len(d["task002_scfv"]["A"]) == 192
print(f"OK fixed_pos.jsonl: 192 fixed / 50 editable, union covers 1-242: {sorted(editable_all + fixed_all) == list(range(1, 243))}")
