# Rebuild complex with worker-compatible layout: A=VH first, B=VL, C=HER2; also antibody-only fallback
src = "inputs/complex_fv_her2.pdb"
lines = [l for l in open(src) if l.startswith("ATOM")]
by_chain = {}
order = []
for l in lines:
    ch = l[21]
    if ch not in by_chain:
        by_chain[ch] = []
        order.append(ch)
    by_chain[ch].append(l)
print("chains in current file order:", order, {c: len(set(l[22:26] for l in by_chain[c])) for c in order})

rename = {"H": "A", "L": "B", "C": "C"}
new_order = ["H", "L", "C"]  # VH first, then VL, then HER2

def write_reordered(path, chains):
    counters = {}
    out = []
    for ch in chains:
        counters[ch] = 0
        for l in by_chain[ch]:
            counters[ch] += 1
            out.append(l[:21] + rename[ch] + "%4d" % counters[ch] + l[26:])
    open(path, "w").write("".join(out))
    print(path, "chains:", [rename[c] for c in chains], "atoms:", len(out))

write_reordered("inputs/complex_vhvl_her2.pdb", new_order)
write_reordered("inputs/fv_vhvl_only.pdb", ["H", "L"])
import hashlib
for f in ("inputs/complex_vhvl_her2.pdb", "inputs/fv_vhvl_only.pdb"):
    print(f, hashlib.sha256(open(f,'rb').read()).hexdigest())
