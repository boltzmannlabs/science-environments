from igdesign.data.pdb_parser import PDBParserAnnotator
p=PDBParserAnnotator()
f="/home/boltzmann10/.sci/cache/scratch/gal3bp_run/igdesign_input_complex.pdb"
for ch in "ABC":
    r=p.parse_PDB(f,ch)
    seq = r["seq"] if isinstance(r,dict) else r[0]
    coords = r["coords"] if isinstance(r,dict) else None
    n = len(coords) if coords is not None and hasattr(coords,'__len__') else '?'
    print(ch,"| type:",type(r).__name__,"| seq len:",len(seq),"| starts:",seq[:12])
