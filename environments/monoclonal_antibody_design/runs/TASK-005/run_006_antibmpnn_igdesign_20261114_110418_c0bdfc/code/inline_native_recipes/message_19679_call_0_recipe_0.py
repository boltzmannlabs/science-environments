# Does the dataset truncate the VH to the IMGT variable domain? compare tokenized VH block vs full 122
from igdesign.data.datasets.pdb_antibody import PdbAntibodyDataset
PDB="/home/boltzmann10/.sci/cache/scratch/gal3bp_run/igdesign_input_complex.pdb"
cfg={"pdb":"igdesign_input_complex","pdb_path":PDB,
 "heavy":{"chain":"A","has_sequence":True,"has_coords":True,"sequence":None},
 "light":{"chain":"B","has_sequence":True,"has_coords":True,"coords":None},
 "antigens":[{"chain":"C","has_sequence":True,"has_coords":True,"sequence":None}],
 "epitopes":{},"num_samples":1,"name":"igdesign_input_complex"}
ds=PdbAntibodyDataset([cfg],include_light_chains=True,ag_crop_method="none")
item=ds[0]
seqs=item["sequences"]
VH="QVQLVQSGAEVKKPGSSVKVSCRASGDSFSRKYGISWVRQAPGQGFEWMGTIMPIVGLTTSAQKFQGRVTITADKSTSTAHMELNSLTSEDTAIYYCARDEIIGARPHWFDSWGQGTLVTVS"
print("seq[0]==full VH(122):", seqs[0]==VH)
# heavy block = first 122 tokens (chain_id 0)
print("no truncation: positions in cfg = 0-based indices into seq[0]")
