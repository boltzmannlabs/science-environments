# Trim H to '...TVLTVSS' (122) and L to '...GTKVEIK' (107) - standard Fv ends before constant
from Bio.PDB import PDBParser
from Bio.SeqUtils import seq1
import pathlib, json, hashlib
base=pathlib.Path('/home/boltzmann10/new_agent_scienece_env/antibody_design')
src=base/'src/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z/inputs'
pdb='/home/boltzmann10/Recursive_self_improvement/abscidiff_protenixv2_training_transfer_bundle_20260527/data/interim/cleaned_complexes/8tbq_H_L_P.pdb'
s=PDBParser(QUIET=True).get_structure('8tbq',pdb)[0]
AA={'ALA','ARG','ASN','ASP','CYS','GLN','GLU','GLY','HIS','ILE','LEU','LYS','MET','PHE','PRO','SER','THR','TRP','TYR','VAL'}
def rows(cid,maxid): return [(r.id[1],seq1(r.get_resname())) for r in s[cid] if r.get_resname() in AA and r.id[1]<=maxid]
H=rows('H',122); L=rows('L',107); P=rows('P',184)
seqH=''.join(a for _,a in H); seqL=''.join(a for _,a in L); seqP=''.join(a for _,a in P)
print(len(seqH),seqH[-20:],len(seqL),seqL[-20:])
h_cdr=set(range(25,31))|set(range(46,59))|set(range(96,113))
l_cdr=set(range(26,30))|set(range(44,51))|set(range(73,82))
def masked(rr,cdr): return ''.join(a if i not in cdr else 'X' for i,a in rr)
fasta=f">H\n{masked(H,h_cdr)}\n>L\n{masked(L,l_cdr)}\n>A\n{seqP}\n"
(src/'8tbq_sns101_allcdr_design.fasta').write_text(fasta)
(src/'native_cdr_sequences.json').write_text(json.dumps({'H':seqH,'L':seqL,'P':seqP,'h_cdr_author':sorted(h_cdr),'l_cdr_author':sorted(l_cdr)},indent=2)+'\n')
print('FASTA:'); print(fasta)
print('sha',hashlib.sha256(fasta.encode()).hexdigest())
