from Bio.PDB import PDBParser
from Bio.Data import IUPACData
ol = IUPACData.protein_letters_3to1_extended
p = PDBParser(QUIET=True)
struct = p.get_structure("h5", "/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_002_pdl1_epitope_targeted_scfv_design/evidence/reference/task002_h5_pdl1_model_0.pdb")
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
    open(f"/home/boltzmann10/.sci/cache/scratch/h5_{cid}.fa","w").write(f">h5_{cid}\n{s}\n")
print("saved")
