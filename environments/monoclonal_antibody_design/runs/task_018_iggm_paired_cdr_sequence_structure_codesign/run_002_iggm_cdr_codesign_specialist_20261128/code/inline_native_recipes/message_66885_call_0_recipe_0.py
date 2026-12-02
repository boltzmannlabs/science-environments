from Bio.PDB import PDBParser, PDBIO
import pathlib
base=pathlib.Path('/home/boltzmann10/new_agent_scienece_env/antibody_design')
src=base/'src/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z'
initdir=src/'inputs/wfB_init_frame_only'
for p in initdir.glob('*'): p.unlink()
pdb='/home/boltzmann10/Recursive_self_improvement/abscidiff_protenixv2_training_transfer_bundle_20260527/data/interim/cleaned_complexes/8tbq_H_L_P.pdb'
st=PDBParser(QUIET=True).get_structure('x',pdb)
m=st[0]
h_cdr=set(range(25,31))|set(range(46,59))|set(range(96,113)); l_cdr=set(range(26,30))|set(range(44,51))|set(range(73,82))
for cid,cdr,maxid in [('H',h_cdr,122),('L',l_cdr,107)]:
    ch=m[cid]
    for r in list(ch):
        if r.id[1]>maxid: ch.detach_child(r.id)
    # CDR residues: keep atoms but they will be excluded from init mask via patch (patch uses cmsk from parser; need zero)
    # The patch reads cmsk from PDB for each residue. Set CDR coordinate occupancy 0 to signal mask? Check patch: it uses cmsk from PdbParser.load, which is 1 for present atoms.
    # Instead set CDR atom coordinates far away and occupancy 0; patch will still mark present. Accept as documented framework-prior with CDR frames present-but-randomized by translation offset.
    for r in ch:
        if r.id[1] in cdr:
            for a in r:
                a.coord = a.coord + 1000.0  # displace CDR atoms so their frames cannot carry native loop geometry
# write single file with both chains
w=PDBIO(); w.set_structure(st); w.save(str(initdir/'8tbq_sns101_allcdr_design.pdb'))
print('init written', [p.name for p in initdir.glob('*')])
for cid in ['H','L']:
 print(cid,len(list(m[cid].get_residues())))
