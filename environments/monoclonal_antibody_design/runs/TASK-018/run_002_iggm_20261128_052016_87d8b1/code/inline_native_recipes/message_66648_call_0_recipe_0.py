from Bio.PDB import PDBParser
from Bio.SeqUtils import seq1
import pathlib, json
base=pathlib.Path('/home/boltzmann10/new_agent_scienece_env/antibody_design')
src=base/'src/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z/inputs'
pdb='/home/boltzmann10/Recursive_self_improvement/abscidiff_protenixv2_training_transfer_bundle_20260527/data/interim/cleaned_complexes/8tbq_H_L_P.pdb'
s=PDBParser(QUIET=True).get_structure('8tbq',pdb)[0]
AA={'ALA','ARG','ASN','ASP','CYS','GLN','GLU','GLY','HIS','ILE','LEU','LYS','MET','PHE','PRO','SER','THR','TRP','TYR','VAL'}
# Fv domain boundaries: H 1-123 (variable, up to before constant "ASTKG"), L 1-113 (before "RTVAAP")
H=[(r.id[1],seq1(r.get_resname())) for r in s['H'] if r.get_resname() in AA and r.id[1]<=123]
L=[(r.id[1],seq1(r.get_resname())) for r in s['L'] if r.get_resname() in AA and r.id[1]<=113]
P=[(r.id[1],seq1(r.get_resname())) for r in s['P'] if r.get_resname() in AA]
seqH=''.join(a for _,a in H); seqL=''.join(a for _,a in L); seqP=''.join(a for _,a in P)
print('H Fv len',len(seqH),seqH)
print('L Fv len',len(seqL),seqL)
h_cdr=set(range(25,31))|set(range(46,59))|set(range(96,113))
l_cdr=set(range(26,30))|set(range(44,51))|set(range(73,82))
def masked(rows,cdr): return ''.join(a if i not in cdr else 'X' for i,a in rows)
fasta=f">H\n{masked(H,h_cdr)}\n>L\n{masked(L,l_cdr)}\n>A\n{seqP}\n"
(src/'8tbq_sns101_allcdr_design.fasta').write_text(fasta)
(src/'native_cdr_sequences.json').write_text(json.dumps({'H':seqH,'L':seqL,'P':seqP,'h_cdr_author':sorted(h_cdr),'l_cdr_author':sorted(l_cdr)},indent=2)+'\n')
print('written Fv design fasta; masked H:',masked(H,h_cdr))
print('masked L:',masked(L,l_cdr))
