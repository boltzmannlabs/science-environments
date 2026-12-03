from collections import Counter, defaultdict
p = "/home/boltzmann10/science-environments/environments/antibody_design/src/task_009_trem2_scfv_design/run_003_agcdr_backbone/inputs/agcdr_sample7_design_input.pdb"
atoms = defaultdict(list); seqs = {}
seen=set()
for ln in open(p):
    if ln.startswith("ATOM"):
        atoms[(ln[21], int(ln[22:26]))].append(ln[12:16].strip())
        k=(ln[21],int(ln[22:26]))
        if k not in seen:
            seen.add(k); seqs.setdefault(ln[21], []).append(ln[17:20].strip())
print("chains:", {c: len(v) for c,v in seqs.items()})
print("atom sets:", Counter(tuple(sorted(v)) for v in atoms.values()).most_common(4))
print("chain A present:", "A" in seqs)
