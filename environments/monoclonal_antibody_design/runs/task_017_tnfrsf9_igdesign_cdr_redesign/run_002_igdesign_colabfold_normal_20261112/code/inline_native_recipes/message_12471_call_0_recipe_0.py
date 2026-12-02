from sci_tools import terminal
script = r'''
from Bio.PDB import PDBParser
PDB="/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/src/task_017_tnfrsf9_igdesign_cdr_redesign/runs/20261112_tnfrsf9_igdesign_reconstruction/inputs/reference_structure_6MI2.pdb"
p=PDBParser(QUIET=True); s=p.get_structure("6mi2",PDB)
print("models:", [m.id for m in s])
for m in s:
    print("model", m.id, "chains:", [c.id for c in m])
'''
open("/home/boltzmann10/.sci/cache/scratch/tnfrsf9/dbg_chains.py","w").write(script)
out = terminal("/home/boltzmann10/anaconda3/envs/igdesign/bin/python /home/boltzmann10/.sci/cache/scratch/tnfrsf9/dbg_chains.py 2>&1")
print(out["output"][:800])
