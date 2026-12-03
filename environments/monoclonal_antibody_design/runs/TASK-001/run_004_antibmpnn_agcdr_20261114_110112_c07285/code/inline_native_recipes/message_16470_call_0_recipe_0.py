src = "inputs/complex_fv_her2.pdb"
lines = [l for l in open(src) if l.startswith("ATOM")]
by_chain = {}
for l in lines:
    ch = l[21]
    by_chain.setdefault(ch, []).append(l)

rename = {"H": "A", "L": "B", "A": "C"}   # old->new: A was HER2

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

write_reordered("inputs/complex_vhvl_her2.pdb", ["H", "L", "A"])
write_reordered("inputs/fv_vhvl_only.pdb", ["H", "L"])
import hashlib
for f in ("inputs/complex_vhvl_her2.pdb", "inputs/fv_vhvl_only.pdb"):
    print(f, hashlib.sha256(open(f,'rb').read()).hexdigest())
# verify chain A starts with VH sequence prefix
vh = "EVQLVESGGGLVQPGGSLRLSCAAS"
first = [l for l in open("inputs/complex_vhvl_her2.pdb") if l.startswith("ATOM")][:20]
res = {}
for l in first:
    res.setdefault(int(l[22:26]), l[17:20])
print("first A residues:", [res[k] for k in sorted(res)][:10])
