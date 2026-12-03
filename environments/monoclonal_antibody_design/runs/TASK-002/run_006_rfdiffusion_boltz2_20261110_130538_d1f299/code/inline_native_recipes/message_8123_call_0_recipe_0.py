from Bio.PDB import PDBParser
from Bio.Data import IUPACData
ol = {k.upper():v for k,v in IUPACData.protein_letters_3to1_extended.items()}
p = PDBParser(QUIET=True)
struct = p.get_structure("h5", "/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_002_pdl1_epitope_targeted_scfv_design/evidence/reference/task002_h5_pdl1_model_0.pdb")
def chseq(ch):
    s=""
    for r in ch.get_residues():
        if r.get_id()[0]!=' ': continue
        rn=r.get_resname().upper()
        if rn in ol: s+=ol[rn]
    return s
seqs={ch.get_id():chseq(ch) for ch in struct.get_chains()}
vh=seqs['B']; vl=seqs['C']
# IMGT CDR3: from C before the CDR to F/Y of FGFT (heavy) / F/G of FGFT (light)
# Heavy CDR3: between the conserved C (position ~23 in VH) and the FGFT motif
import re
# Find C before CDR3
ci = vh.rfind('C', 0, vh.find('FGF') if 'FGF' in vh else len(vh))
# H5 heavy: ...RAEDTAVYYCWPYSIV... then FGF? Let's print around
print("VH tail:", vh[-40:])
print("VL tail:", vl[-40:])
# CDR3-H: from C (after VYY) to the residue before F of FGFT
def cdr3(seq):
    # find the last C that starts CDR3 (after VYY or similar)
    m = re.search(r'(VYY|YY)C(.+?)(FG[FT]|F/G)', seq)
    if m: return m.group(2)
    return None
h_cdr3 = cdr3(vh); l_cdr3 = cdr3(vl)
print("H5 CDR3-H:", h_cdr3)
print("H5 CDR3-L:", l_cdr3)
# Save
open("/home/boltzmann10/.sci/cache/scratch/h5_cdrs.json","w").write(__import__('json').dumps({"vh":vh,"vl":vl,"cdr3h":h_cdr3,"cdr3l":l_cdr3}))
# Candidate CDR3-H (from Antibody_Prediction)
cand_cdr3h = {"rf1_d5":"AYSSIASAGGGFYAMDY","rf1_d2":"AYSRLDSAGGGFYAMDY","rf1_d3":"GLSSLASAGGGFYAMDY","rf0_d5":"AYTNNGSSGGFYAMDY","rf0_d0":"AYTSNSSSGGFYAMDY"}
from difflib import SequenceMatcher
print("\nCDR3-H identity to H5 CDR3-H (%s):" % h_cdr3)
for c,v in cand_cdr3h.items():
    ident = SequenceMatcher(None, v, h_cdr3).ratio()
    print(f"  {c}: {v}  identity={ident:.2f}")
