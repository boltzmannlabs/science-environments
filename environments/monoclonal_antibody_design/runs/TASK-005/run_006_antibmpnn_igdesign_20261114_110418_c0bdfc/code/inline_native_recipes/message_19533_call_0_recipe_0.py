from Bio.PDB import PDBParser
from Bio.SeqUtils import seq1
E="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/tabtoolnil/antibody_design/src/task_009_trem2_scfv_design/run_001_antibmpnn_matched/inputs/prepared/trem2_antibody_HL.pdb"
E=E.replace("tabtoolnil","new_agent_scienece_env/science-environments/environments")
s=PDBParser(QUIET=True).get_structure("x",E)
seqs={}
for ch in s[0]:
    seqs[ch.id]="".join(seq1(r["CA"].get_parent().resname) if False else seq1(r.resname) for r in ch if r.id[0]==" ")
ref=json.load(open(E.replace("/prepared/trem2_antibody_HL.pdb","")+"/../inputs/cdr_mask.json")) if False else None
import json
M=json.load(open("/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_009_trem2_scfv_design/run_001_antibmpnn_matched/inputs/cdr_mask.json"))
ok=True
for chain, ranges in (("H",[(28,35),(53,60),(99,112)]),("L",[(27,32),(50,52),(89,97)])):
    n=len(seqs[chain])
    for lo,hi in ranges:
        good = hi<=n
        print(f"{chain} {lo}-{hi}: {'OK' if good else 'EXCEEDS'} (len {n})")
        ok&=good
# assert sequences match reference
VH=M["reference_scFv"]["VH"]; VL=M["reference_scFv"]["VL"]
print("H==VH:", seqs["H"]==VH, "| L==VL:", seqs["L"]==VL)
# what residues are in the corrected L windows (sanity: CDR-flavor residues)
for lo,hi in [(27,32),(50,52),(89,97)]:
    print(f"L {lo}-{hi}:", seqs["L"][lo-1:hi])
for lo,hi in [(28,35),(53,60),(99,112)]:
    print(f"H {lo}-{hi}:", seqs["H"][lo-1:hi])
print("MASK_OK" if ok and seqs["H"]==VH and seqs["L"]==VL else "MASK_FAIL")
