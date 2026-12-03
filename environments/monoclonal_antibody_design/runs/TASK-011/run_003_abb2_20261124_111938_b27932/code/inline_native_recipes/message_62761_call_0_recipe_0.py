from Bio.PDB import PDBParser
from Bio.SeqUtils import seq1
p=PDBParser(QUIET=True).get_structure('p','/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign/benchmark_recovery_20261126T050919Z/il17a_results/abb2_native_control.pdb')
for ch in p[0]:
    ids=[r.id for r in ch if r.id[0]==' ']
    s=''.join(seq1(r.get_resname()) for r in ch if r.id[0]==' ')
    print('chain',ch.id,'nres',len(ids),'first ids',ids[:8],'last ids',ids[-5:])
    print('  seq',s[:60],'...',s[-20:])
