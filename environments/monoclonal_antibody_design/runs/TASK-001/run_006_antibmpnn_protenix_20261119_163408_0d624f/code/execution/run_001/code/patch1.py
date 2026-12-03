#!/usr/bin/env python
"""Repair patch: rewrite the mask-span helper in e1_driver.py stage_reference.

Replaces the invalid walrus-in-comprehension line with a plain function.
Only this helper changes; all gates and scientific logic untouched.
"""
import re
from pathlib import Path

P = Path("code/e1_driver.py")
src = P.read_text()

BAD = '        "mask": {k: {"spans": [f"{v[0]}-{v[-1]}" for v in [list(g) for _, g in itertools.groupby(v := sorted(MASK[k]), key=lambda x: x - MASK[k].index(x))]] } for k in MASK},'
GOOD = '        "mask": mask_spans(),'

assert BAD in src, "expected bad line not found (already patched?)"
src = src.replace(BAD, GOOD)

HELPER = '''

def mask_spans():
    out = {}
    for k in MASK:
        pos = sorted(MASK[k])
        runs, run = [], [pos[0]]
        for a, b in zip(pos, pos[1:]):
            if b == a + 1:
                run.append(b)
            else:
                runs.append(run)
                run = [b]
        runs.append(run)
        out[k] = {"spans": [f"{r[0]}-{r[-1]}" for r in runs], "positions": pos}
    return out

'''

anchor = "# ---------- QC ----------"
assert anchor in src
src = src.replace(anchor, HELPER + anchor, 1)
P.write_text(src)

import ast
ast.parse(P.read_text())
print("patched + syntax OK")
