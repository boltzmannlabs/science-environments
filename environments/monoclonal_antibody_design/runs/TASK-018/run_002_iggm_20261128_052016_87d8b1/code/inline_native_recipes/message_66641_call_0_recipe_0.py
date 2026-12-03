from Bio.PDB import PDBParser
from Bio.SeqUtils import seq1
import pathlib, json, hashlib, shutil
base=pathlib.Path('/home/boltzmann10/new_agent_scienece_env/antibody_design')
run=base/'task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z'
src=base/'src/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z'
prep=src/'inputs'; prep.mkdir(parents=True,exist_ok=True)
pdb=pathlib.Path('/home/boltzmann10/Recursive_self_improvement/abscidiff_protenixv2_training_transfer_bundle_20260527/data/interim/cleaned_complexes/8tbq_H_L_P.pdb')
s=PDBParser(QUIET=True).get_structure('8tbq',str(pdb))[0]
AA={'ALA','ARG','ASN','ASP','CYS','GLN','GLU','GLY','HIS','ILE','LEU','LYS','MET','PHE','PRO','SER','THR','TRP','TYR','VAL'}
def chain_seq(cid):
    return [(r.id[1],seq1(r.get_resname())) for r in s[cid] if r.get_resname() in AA]
H=chain_seq('H'); L=chain_seq('L'); P=chain_seq('P')
# author CDR residue index ranges from research (frozen)
h_cdr=set(list(range(25,31))+list(range(46,59))+list(range(96,113)))
l_cdr=set(list(range(26,30))+list(range(44,51))+list(range(73,82)))
def masked(rows,cdr): return ''.join(a if i not in cdr else 'X' for i,a in rows)
seqH=''.join(a for _,a in H); seqL=''.join(a for _,a in L); seqP=''.join(a for _,a in P)
fasta=f">H\n{masked(H,h_cdr)}\n>L\n{masked(L,l_cdr)}\n>A\n{seqP}\n"
fp=prep/'8tbq_sns101_allcdr_design.fasta'; fp.write_text(fasta)
# native full (withheld from generation; sealed for scoring)
native=prep/'native_cdr_sequences.json'
native.write_text(json.dumps({'H':seqH,'L':seqL,'P':seqP,'h_cdr_author':sorted(h_cdr),'l_cdr_author':sorted(l_cdr)},indent=2)+'\n')
# antigen-only PDB: chain P -> chain A, renumber to 1..152? IgGM expects chain A numbering, epitope list refers to chain A residues.
# keep author numbering P (33..184) mapped to A: use original author numbers as epitope list (research says antigen chain A residues for epitope; need consistency)
from Bio.PDB import PDBIO
import io
ant=s['P'].copy(); ant.id='A'
for r in ant: r.parent.id='A'
w=PDBIO(); w.set_structure(ant); out=prep/'8tbq_vista_antigen_only.pdb'; w.save(str(out))
# Verify antigen sequence from PDB
s2=PDBParser(QUIET=True).get_structure('a',str(out))[0]
print('chains',[c.id for c in s2], 'res',len(list(s2['A'].get_residues())))
print('masked H:',masked(H,h_cdr))
print('masked L:',masked(L,l_cdr))
print('hashes:',hashlib.sha256(fp.read_bytes()).hexdigest()[:12],hashlib.sha256(out.read_bytes()).hexdigest()[:12])
