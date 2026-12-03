from Bio.PDB import PDBParser
from Bio.SeqUtils import seq1
p="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_005_gal3bp_glycan_aware_interface_refinement/gal3bp_results/inputs/gal3bp_w1_ref_complex/ref_rank1_clean.pdb"
s=PDBParser(QUIET=True).get_structure("x",p)
for ch in s[0]:
    res=[r for r in ch if r.id[0]==" "]
    seq="".join(seq1(r.resname) for r in res)
    print(f"chain {ch.id}: n={len(res)} range {res[0].id[1]}-{res[-1].id[1]}")
    print("  seq[:25]:", seq[:25])
# VH ref sequence for position mapping
VH="QVQLVQSGAEVKKPGSSVKVSCRASGDSFSRKYGISWVRQAPGQGFEWMGTIMPIVGLTTSAQKFQGRVTITADKSTSTAHMELNSLTSEDTAIYYCARDEIIGARPHWFDSWGQGTLVTVS"
print("VH len:", len(VH))
