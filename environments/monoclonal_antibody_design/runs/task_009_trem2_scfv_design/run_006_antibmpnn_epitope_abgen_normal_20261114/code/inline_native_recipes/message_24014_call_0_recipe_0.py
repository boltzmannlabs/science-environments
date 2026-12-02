from pathlib import Path
from collections import Counter, defaultdict
p = Path("/home/boltzmann10/science-environments/environments/antibody_design/src/task_009_trem2_scfv_design/run_003_epitope_abgen_local/outputs/correction_v2/trem2_ref_scFv_T009_v2_all_CDR_platform_sample003_seed2029.pdb")
Hdes = set(range(28,36))|set(range(53,61))|set(range(99,113)); Ldes = set(range(27,33))|set(range(50,53))|set(range(89,98))
atoms = defaultdict(list)
for ln in open(p):
    if ln.startswith("ATOM"):
        atoms[(ln[21], int(ln[22:26]))].append((ln[12:16].strip(), ln[17:20].strip()))
des_atoms = Counter(); des_n = 0
for (ch, rn), lst in atoms.items():
    if (ch=="H" and rn in Hdes) or (ch=="L" and rn in Ldes):
        des_n += 1
        names = sorted(a for a,_ in lst)
        des_atoms[tuple(names)] += 1
print("design residues:", des_n)
for k,v in des_atoms.items(): print(" atom set:", k, "x", v)
# framework atom sets for comparison
fw_atoms = Counter()
for (ch, rn), lst in atoms.items():
    if ch=="A" or (ch=="H" and rn not in Hdes) or (ch=="L" and rn not in Ldes):
        fw_atoms[tuple(sorted(a for a,_ in lst))] += 1
print("context atom sets (top 3):", fw_atoms.most_common(3))
