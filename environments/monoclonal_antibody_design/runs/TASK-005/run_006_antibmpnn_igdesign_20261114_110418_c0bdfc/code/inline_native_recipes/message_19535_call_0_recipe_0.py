from Bio.PDB import PDBParser
from Bio.SeqUtils import seq1
import json
E="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_009_trem2_scfv_design/run_001_antibmpnn_matched"
s=PDBParser(QUIET=True).get_structure("x",f"{E}/inputs/prepared/trem2_antibody_HL.pdb")
seqs={ch.id:"".join(seq1(r.resname) for r in ch if r.id[0]==" ") for ch in s[0]}
M=json.load(open(f"{E}/inputs/cdr_mask.json"))
VH=M["reference_scFv"]["VH"]; VL=M["reference_scFv"]["VL"]
ok=True
for chain, ranges in (("H",[(28,35),(53,60),(99,112)]),("L",[(27,32),(50,52),(89,97)])):
    n=len(seqs[chain])
    for lo,hi in ranges:
        good=hi<=n; ok&=good
        print(f"{chain} {lo}-{hi}: {'OK' if good else 'EXCEEDS'} (len {n})")
print("H==VH:", seqs["H"]==VH, "| L==VL:", seqs["L"]==VL)
for lo,hi in [(27,32),(50,52),(89,97)]: print(f"L {lo}-{hi}:", seqs["L"][lo-1:hi])
for lo,hi in [(28,35),(53,60),(99,112)]: print(f"H {lo}-{hi}:", seqs["H"][lo-1:hi])
print("MASK_OK" if ok and seqs["H"]==VH and seqs["L"]==VL else "MASK_FAIL")
