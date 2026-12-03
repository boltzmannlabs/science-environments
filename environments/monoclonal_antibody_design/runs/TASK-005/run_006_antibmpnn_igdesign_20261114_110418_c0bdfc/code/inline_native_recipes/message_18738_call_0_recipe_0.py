# Rebuild CDR 1-based windows from ANARCI directly (only non-gap IMGT positions)
path="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_005_gal3bp_glycan_aware_interface_refinement/gal3bp_w1_ref_complex/inputs/anarci_out"
cur=None; idx=0; maps={"H":{},"L":{}}
for line in open(path):
    if line.startswith("# BDBV43_VH"): cur="H"; idx=0; continue
    if line.startswith("# BDBV43_VL"): cur="L"; idx=0; continue
    if line.startswith("//"): cur=None; continue
    parts=line.split()
    if cur and parts and parts[0]==cur and len(parts)>=2:
        idx+=1
        try: imgt=int(parts[1])
        except ValueError: continue
        maps[cur][imgt]=idx
def w(chain, lo, hi):
    vs=[maps[chain][k] for k in range(lo,hi+1) if k in maps[chain]]
    return f"{min(vs)}-{max(vs)}" if vs else "-"
# IMGT CDR defs: H1 27-38, H2 56-65, H3 105-117 (IMGT); L1 27-38, L2 55-61 (IMGT), L3 105-117
print("A (VH):", {"H1":w("H",27,38), "H2":w("H",56,65), "H3":w("H",105,117)})
print("B (VL):", {"L1":w("L",27,38), "L2":w("L",55,61), "L3":w("L",105,117)})
