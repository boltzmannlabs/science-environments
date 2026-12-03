import json, torch
from pathlib import Path
SRC = Path("/home/boltzmann10/science-environments/environments/antibody_design/src/task_009_trem2_scfv_design/run_003_epitope_abgen_local")
ft = torch.load(SRC/"inputs/local_run1/features/000_trem2_ref_scFv_T009_platform.pt", map_location="cpu", weights_only=False)
seq = "".join(ft["aa_vocab"][int(i)] for i in ft["aatype"]) if "aa_vocab" in ft else None
print("L_eff:", len(ft["aatype"]))
print("residue_keys[0:5]", ft["residue_keys"][:5], "... chain H len", sum(1 for k in ft["residue_keys"] if k.split(':')[0]=='H') if isinstance(ft["residue_keys"], list) else "tensor?")
dm = ft["design_mask"].bool().numpy()
print("design_mask sum:", int(dm.sum()))
print("imgt_numbering type:", type(ft["imgt_numbering"]), str(ft["imgt_numbering"])[:200])
print("selected_cdrs:", ft["selected_cdrs"], "mask_source:", ft["mask_source"])
# contract: H 28-35,53-60,99-112; L 27-32,50-52,89-97
H = [28,35,53,60,99,112]; L = [27,32,50,52,89,97]
exp = [k for k in ft["residue_keys"] if k[0]=='H' and any(a<=int(k.split(':')[1].split('\"')[0])<=b for a,b in [(28,35),(53,60),(99,112)])]
