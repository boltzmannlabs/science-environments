from igdesign.data.pdb_parser import PDBParserAnnotator
p=PDBParserAnnotator()
f="/home/boltzmann10/.sci/cache/scratch/gal3bp_run/igdesign_input_complex.pdb"
for ch in "ABC":
    seq,coords=p.parse_PDB(f,ch)
    print(ch,"len:",len(seq),seq[:15],"coords:",None if coords is None else len(coords))
