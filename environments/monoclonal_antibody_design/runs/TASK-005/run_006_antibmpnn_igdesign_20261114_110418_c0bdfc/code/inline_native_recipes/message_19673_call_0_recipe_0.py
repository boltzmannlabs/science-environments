from igdesign.data.pdb_parser import PDBParserAnnotator
p=PDBParserAnnotator()
f="/home/boltzmann10/.sci/cache/scratch/gal3bp_run/igdesign_input_complex.pdb"
r=p.parse_PDB(f,"A")
print(type(r), r if not hasattr(r,'shape') else r.shape)
