# fix epiRec offset properly: map crystal epitope (PDB numbering 532-603) to construct numbering
# 1N8Z chain C residues 1-607 (SEQRES construct), crystal contacts list PDB resids 532-603 for HER2
# Bolt2 construct numbering = SEQRES index = PDB resid (deposited sequential). So NO offset needed —
# verify: predicted interface nums were 509-563; crystal 532-603. Domain IV spans ~500-607 in ECD.
import json
ev = json.load(open("../../results/task_001_her2_trastuzumab_interaction_optimization/run_001_antibmpnn_matched/raw/evaluation.json"))
print({r["candidate"]: r["epitope_recovery_rec2"] for r in ev})
