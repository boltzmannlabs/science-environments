from Bio.PDB import PDBParser
from Bio.SeqUtils import seq1
p=PDBParser(QUIET=True).get_structure('r','/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign/inputs/6ppg.pdb')
for ch in p[0]:
    if ch.id not in ('H','L'): continue
    ids=[r.id for r in ch if r.id[0]==' ']
    s=''.join(seq1(r.get_resname()) for r in ch if r.id[0]==' ')
    print('chain',ch.id,'nres',len(ids))
    print('  first 12 ids',ids[:12])
    print('  ids around 26-33', [i for i in ids if 25<=i[1]<=34])
    print('  first seq 40',s[:40])
