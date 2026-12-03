from igdesign.data.datasets.pdb_antibody import PdbAntibodyDataset
PDB="/home/boltzmann10/.sci/cache/scratch/gal3bp_run/igdesign_input_complex.pdb"
cfg={"pdb":"igdesign_input_complex","pdb_path":PDB,
 "heavy":{"chain":"A","has_sequence":True,"has_coords":True,"sequence":None},
 "light":{"chain":"B","has_sequence":True,"has_coords":True,"coords":None},
 "antigens":[{"chain":"C","has_sequence":True,"has_coords":True,"sequence":None}],
 "epitopes":{},"num_samples":1,"name":"igdesign_input_complex"}
ds=PdbAntibodyDataset([cfg],include_light_chains=True,ag_crop_method="none")
item=ds[0]
seqs=item["sequences"]; print("sequences type:", type(seqs))
# raw_sequences dict
raw=item["raw_sequences"]; print("raw_sequences keys:", list(raw.keys()) if isinstance(raw,dict) else "?")
import torch
cid=item["chain_ids"]; print("chain_ids unique:", torch.unique(cid).tolist())
# lengths per chain id
for c in torch.unique(cid).tolist():
    n=int((cid==c).sum()); print(f"  chain_id {c}: {n} residues")
# heavy chain = first block? check sequences list
if isinstance(seqs,list):
    for i,s in enumerate(seqs): print(f"seq[{i}] len {len(s)}: {s[:20]}")
# find VH start in concatenated tokens: locate first residue of each chain block
tok=item["tokenized_sequences"]
print("total tokens:", len(tok))
