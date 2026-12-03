import json, glob, os
from Bio.PDB import PDBParser
from Bio.SeqUtils import seq1
root='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_017_tnfrsf9_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
jobs=json.load(open(root+'/raw/af2_jobs.json'))
for tag in jobs:
    pdb=sorted(glob.glob(f'{root}/structures/{tag}/**/*unrelaxed_rank_001_*.pdb',recursive=True))[0]
    s=PDBParser(QUIET=True).get_structure('m',pdb)
    vh=''.join(seq1(r.get_resname()) for r in s[0]['A'] if r.id[0]==' ')
    def cdr(v): return (v[25:33],v[50:58],v[96:105])
    print(tag,'->',cdr(vh))
