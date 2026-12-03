from Bio.PDB import PDBParser, PDBIO
from Bio.SeqUtils import seq1
import pathlib, json, shutil
base=pathlib.Path('/home/boltzmann10/new_agent_scienece_env/antibody_design')
src=base/'src/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z'
inp=src/'inputs'; initdir=inp/'wfB_init_frame_only'; initdir.mkdir(exist_ok=True)
pdb='/home/boltzmann10/Recursive_self_improvement/abscidiff_protenixv2_training_transfer_bundle_20260527/data/interim/cleaned_complexes/8tbq_H_L_P.pdb'
s=PDBParser(QUIET=True).get_structure('8tbq',pdb)[0]
h_cdr=set(range(25,31))|set(range(46,59))|set(range(96,113)); l_cdr=set(range(26,30))|set(range(44,51))|set(range(73,82))
for cid,cdr,maxid in [('H',h_cdr,122),('L',l_cdr,107)]:
    st=PDBParser(QUIET=True).get_structure('x',pdb)
    m=st[0]
    # remove CDR residues entirely from a copy -> init holds framework only; pad missing with dummy? IgGM init expects full length frames: use native coords for framework, zero coords for CDR via cmsk=0
    ch=m[cid]
    for r in list(ch):
        if r.id[1] in cdr or r.id[1]>maxid: ch.detach_child(r.id)
    w=PDBIO(); w.set_structure(st); w.save(str(initdir/f'init_{cid}_framework_only.pdb'))
    print(cid,'framework residues kept',len(list(m[cid].get_residues())))
print('init files:',[p.name for p in initdir.glob('*')])
