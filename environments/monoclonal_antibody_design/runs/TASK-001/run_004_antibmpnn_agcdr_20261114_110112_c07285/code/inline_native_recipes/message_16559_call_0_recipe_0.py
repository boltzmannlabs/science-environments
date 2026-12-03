# Rebuild with proper TER + END records, A=VH, B=VL, C=HER2
lines = [l for l in open("complex_vhvl_her2.pdb") if l.startswith("ATOM")]
by_chain = {}
order = []
for l in lines:
    ch = l[21]
    if ch not in by_chain:
        by_chain[ch] = []
        order.append(ch)
    by_chain[ch].append(l)
print("order:", order)

out = []
ter_serial = max(int(l[6:11]) for l in lines)
ser = ter_serial
for ch in order:
    for l in by_chain[ch]:
        out.append(l)
    ser += 1
    resname = by_chain[ch][-1][17:20]
    out.append("TER   %5d      %3s %s%4d%s\n" % (ser, resname, ch, int(by_chain[ch][-1][22:26]), by_chain[ch][-1][26]))
out.append("END\n")
with open("complex_vhvl_her2_ter.pdb", "w") as f:
    f.writelines(out)
import hashlib
print("sha256:", hashlib.sha256(open("complex_vhvl_her2_ter.pdb","rb").read()).hexdigest())
# sanity: residues per chain
seen = {}
for l in out:
    if l.startswith("ATOM"):
        seen.setdefault(l[21], set()).add(int(l[22:26]))
print({c: len(s) for c, s in seen.items()})
