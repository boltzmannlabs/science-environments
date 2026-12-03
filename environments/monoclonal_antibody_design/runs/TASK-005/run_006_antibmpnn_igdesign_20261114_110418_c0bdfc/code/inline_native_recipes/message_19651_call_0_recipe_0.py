from igdesign.data.pdb_parser import PDBParserAnnotator
import inspect
p=PDBParserAnnotator()
f="/home/boltzmann10/.sci/cache/scratch/gal3bp_run/igdesign_input_complex.pdb"
# line[11] must equal chain: 'SEQRES   1 A' -> col 11 = 'A'? count: S=0..5,' ',6-9 ser, 10=' ',11=A. OK.
# But get_seqres_seq returned len 0 -> line[19:] split empty?? print one raw entry parse
line="SEQRES   1 A  122   Q   V   Q"
print("col11:", repr(line[11]), "idx:", int(line[6:10]), "res:", line[19:].split()[:3])
sr=p.get_seqres_seq(f,"A")
print("len:", len(sr))
# maybe MSE conversion: three2one('MET')? check dict
from igdesign.data.pdb_parser import three2one
print("MET->",three2one("MET"), "MSE->", three2one("MSE"))
