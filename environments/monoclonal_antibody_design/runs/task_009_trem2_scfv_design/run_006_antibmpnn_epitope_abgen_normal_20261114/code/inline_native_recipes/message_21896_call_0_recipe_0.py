import sys
sys.path.insert(0, "/home/boltzmann10/agent_sci_boltpro_errors_tools/igdesign/src")
sys.path.insert(0, "/home/boltzmann10/agent_sci_boltpro_errors_tools/igdesign")
from igdesign.data.datasets.pdb_antibody import PdbAntibodyDataset
PDB = "/home/boltzmann10/science-environments/environments/antibody_design/src/task_009_trem2_scfv_design/run_002_igdesign_local/inputs/igdesign_input_complex.pdb"
cfg = {"pdb": "trem2_hl_ag", "pdb_path": PDB,
       "heavy": {"chain": "A", "has_sequence": True, "has_coords": True, "sequence": None},
       "light": {"chain": "B", "has_sequence": True, "has_coords": True, "coords": None},
       "antigens": [{"chain": "C", "has_sequence": True, "has_coords": True, "sequence": None}],
       "epitopes": {}, "num_samples": 1, "name": "trem2_hl_ag"}
ds = PdbAntibodyDataset([cfg], include_light_chains=True, ag_crop_method="none")
item = ds[0]
import torch
for k in ["res_ids", "chain_ids", "raw_sequences", "sequences", "chain_symbols"]:
    v = item[k]
    if torch.is_tensor(v):
        print(k, "tensor", tuple(v.shape), v[:5] if v.numel() < 400 else "")
    elif isinstance(v, dict):
        for kk, vv in v.items():
            s = str(vv)[:120]
            print(k, kk, type(vv).__name__, s if len(s) < 130 else s[:130])
    else:
        print(k, type(v).__name__, str(v)[:200])
