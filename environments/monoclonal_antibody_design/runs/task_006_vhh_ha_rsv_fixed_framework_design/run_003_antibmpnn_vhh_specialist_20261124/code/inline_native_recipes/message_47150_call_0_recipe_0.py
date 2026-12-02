import re, json
from collections import defaultdict

root = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design/inputs_native"

def parse(path):
    chains = defaultdict(list)  # chain -> list of (resnum, icode, resname, ss)
    for line in open(path):
        if line.startswith(("ATOM", "HETATM")):
            ch = line[21].strip()
            rn = int(line[22:26]); ic = line[26].strip(); rname = line[17:20].strip()
            key = (rn, ic)
            if not chains[ch] or chains[ch][-1][0] != key:
                chains[ch].append((key, rname))
    return chains

report = {}
for pdb, name in [("3eak","3EAK"), ("5vli","5VLI"), ("7luc","7LUC")]:
    ch = parse(f"{root}/{pdb}.pdb")
    entry = {}
    for c, reslist in sorted(ch.items()):
        nums = [k[0] for k,_ in reslist]
        entry[c] = {
            "n_res": len(reslist),
            "range": f"{min(nums)}-{max(nums)}",
            "has_insertions": any(k[1] for k,_ in reslist),
            "first3": "".join([ Bio if False else "" ]) if False else [r for _,r in reslist[:3]],
        }
    report[name] = entry
    print(name, json.dumps(entry)[:600])

# 3EAK chain A residues 1-127 check
ch = parse(f"{root}/3eak.pdb")
a = ch.get("A", [])
nums = [k[0] for k,_ in a]
print("\n3EAK chain A: n_res", len(a), "range", min(nums), max(nums), "gaps:", sorted(set(range(min(nums),max(nums)+1)) - set(nums))[:10])

# 5VLI chain B: check residues 521, 545, 552
ch5 = parse(f"{root}/5vli.pdb")
for target in (521, 545, 552):
    hits = {c: r for c, reslist in ch5.items() for (k, r) in reslist if k[0] == target and not k[1]}
    print(f"5VLI res {target} present in chains:", hits)

# 7LUC: check A305 and B456
ch7 = parse(f"{root}/7luc.pdb")
for c in ("A","B","C"):
    if c in ch7:
        nums = [k[0] for k,_ in ch7[c]]
        print(f"7LUC chain {c}: n_res {len(ch7[c])} range {min(nums)}-{max(nums)}")
for target in (305, 456):
    hits = {c: r for c, reslist in ch7.items() for (k, r) in reslist if k[0] == target and not k[1]}
    print(f"7LUC res {target} present in chains:", hits)
