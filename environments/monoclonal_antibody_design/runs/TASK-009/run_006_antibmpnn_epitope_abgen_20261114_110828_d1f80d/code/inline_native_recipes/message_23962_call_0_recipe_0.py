P = "/home/boltzmann10/science-environments/environments/antibody_design/src/task_009_trem2_scfv_design/run_002_epitope_abgen/inputs/trem2_antibody_HL.pdb"
chains = {}
seen = set()
for ln in open(P):
    if ln.startswith("ATOM") and ln[12:16].strip() == "CA":
        ch, rs = ln[21], int(ln[22:26])
        res = ln[17:20].strip()
        if (ch, rs) in seen: continue
        seen.add((ch, rs)); chains.setdefault(ch, []).append((rs, res))
for ch, lst in chains.items():
    print(f"chain {ch}: n={len(lst)} resseq {lst[0][0]}..{lst[-1][0]} contiguous={all(b[0]-a[0]==1 for a,b in zip(lst,lst[1:]))}")
    # key residues for frame proof
    for target in ([24, 26, 27, 28, 34, 35, 53, 59, 60, 97, 98, 99, 111, 112] if ch=="H" else [27, 32, 42, 47, 50, 52, 65, 67, 89, 97, 104, 112]):
        row = next(((rs, r) for rs, r in lst if rs == target), None)
        print(f"  {ch}{target}: {row[1] if row else '-'}", end="")
    print()
# CYS positions per chain
for ch, lst in chains.items():
    cys = [rs for rs, r in lst if r == "CYS"]
    print(f"chain {ch} CYS at resseq: {cys}")
