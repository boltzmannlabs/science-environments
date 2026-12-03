from igdesign.data.pdb_parser import PDBParserAnnotator
p=PDBParserAnnotator()
print("verbal_flag:", p.verbal_flag)
f="/home/boltzmann10/.sci/cache/scratch/gal3bp_run/igdesign_input_complex.pdb"
import igdesign.data.pdb_parser as m
print("get_seqres_seq defined in:", m.PDBParserAnnotator.get_seqres_seq.__module__ if hasattr(m.PDBParserAnnotator.get_seqres_seq,'__module__') else '?')
import inspect
src=inspect.getsource(p.get_seqres_seq)
print(src[:300])
