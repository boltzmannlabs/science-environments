from igdesign.data.pdb_parser import PDBParserAnnotator
p=PDBParserAnnotator()
f="/home/boltzmann10/.sci/cache/scratch/gal3bp_run/igdesign_input_complex.pdb"
sr=p.get_seqres_seq(f,"A")
print("SEQRES A:", len(sr), sr[:30], "...", sr[-10:])
parsed=p.parse_PDB(f,"A",skip_check=True)
print("PARSED A:", len(parsed[0]), parsed[0][:30], "...", parsed[0][-10:])
print("MATCH:", sr==parsed[0])
if sr!=parsed[0]:
    for i,(a,b) in enumerate(zip(sr,parsed[0])):
        if a!=b: print("first diff at",i,a,b); break
