from Bio.PDB import PDBParser
from Bio.SeqUtils import seq1
p="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_005_gal3bp_glycan_aware_interface_refinement/gal3bp_results/gal3bp_w1_ref_complex/inputs/ref_rank1_clean.pdb"
s=PDBParser(QUIET=True).get_structure("x",p)
for ch in s[0]:
    res=[r for r in ch if r.id[0]==" "]
    print(f"chain {ch.id}: n={len(res)} range {res[0].id[1]}-{res[-1].id[1]}")
    print("  seq[:20]:", "".join(seq1(r.resname) for r in res)[:20])
