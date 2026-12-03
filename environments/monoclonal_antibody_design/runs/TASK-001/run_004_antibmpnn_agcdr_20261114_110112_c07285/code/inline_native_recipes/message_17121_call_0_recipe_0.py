import zipfile
z = zipfile.ZipFile("outputs.zip")
# chain layout of each prediction: which record holds VH+VL vs HER2+VH?
for rec in ("1", "2"):
    pdb = z.read(f"boltz_outputs/boltz_results_{rec}/predictions/{rec}/{rec}_model_0.pdb").decode()
    chains = {}
    for l in pdb.splitlines():
        if l.startswith("ATOM"):
            chains.setdefault(l[21], set()).add(int(l[22:26]))
    print("record", rec, {c: (min(v), max(v), len(v)) for c, v in chains.items()})
    # first residue of each chain
    first = {}
    for l in pdb.splitlines():
        if l.startswith("ATOM"):
            c = l[21]
            if c not in first:
                first[c] = l[17:20]
    print("  first res:", first)
