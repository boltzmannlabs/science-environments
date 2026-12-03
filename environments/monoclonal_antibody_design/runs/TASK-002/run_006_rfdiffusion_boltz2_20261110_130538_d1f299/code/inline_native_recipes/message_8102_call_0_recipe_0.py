import json
from Bio.PDB import PDBParser
from Bio.SeqUtils import seq1
# Extract H5 VH/VL sequences from reference Boltz-2 prediction (built on 35TL sequences)
p = PDBParser(QUIET=True)
struct = p.parse("/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_002_pdl1_epitope_targeted_scfv_design/evidence/reference/task002_h5_pdl1_model_0.pdb")
chains={}
for ch in struct.get_chains():
    seq=""
    for r in ch.get_residues():
        if r.get_id()[0]!=' ' or r.get_resname()=='H2O': continue
        try: seq+=r.get_atom('CA').get_parent().get_resname() and {'GLY':'G','ALA':'A','SER':'S','PHE':'F'}[r.get_resname()] if r.get_resname() in {'GLY','ALA','SER','PHE'} else r.get_resname()[0]
        except Exception: pass
    # simpler: use per-residue one-letter via biotite-free approach
    chains[ch.get_id()] = None
# simpler robust extraction
from Bio.Data import IUPACData
ol = {k:v for k,v in IUPACData.protein_letters_3to1_extended.items()}
def chseq(ch):
    s=""
    for r in ch.get_residues():
        if r.get_id()[0]!=' ': continue
        rn=r.get_resname()
        if rn in ol: s+=ol[rn]
    return s
for ch in struct.get_chains():
    cid=ch.get_id(); s=chseq(ch)
    print("chain",cid,"len",len(s))
    print(s[:80])
    if len(s)>150: open(f"/home/boltzmann10/.sci/cache/scratch/h5_{cid}.fa","w").write(f">h5_{cid}\n{s}\n")
