from Bio.PDB import PDBParser
from Bio.SeqUtils import seq1
import json
p=PDBParser(QUIET=True).get_structure('r','/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign/inputs/6ppg.pdb')
vh=json.load(open('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign/inputs/native_cdrs.json'))['vh_seq']
ch=p[0]['H']
res=[r for r in ch if r.id[0]==' ']
s=''.join(seq1(r.get_resname()) for r in res)
print('ref H seq first 123 == vh?', s[:123]==vh)
print('ref nres',len(res),'seq len',len(s))
print('ids 90-120:', [(r.id[1],r.id[2]) for r in res if 90<=r.id[1]<=120])
print('CDR3 region seq 95-115:', s[94:115])
# predicted
q=PDBParser(QUIET=True).get_structure('q','/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign/benchmark_recovery_20261126T050919Z/il17a_results/abb2_native_control.pdb')
chq=q[0]['H']; resq=[r for r in chq if r.id[0]==' ']
sq=''.join(seq1(r.get_resname()) for r in resq)
print('pred CDR3 region 95-115:',sq[94:115])
print('pred ids 95-115:',[(r.id[1],r.id[2]) for r in resq if 95<=r.id[1]<=115])
