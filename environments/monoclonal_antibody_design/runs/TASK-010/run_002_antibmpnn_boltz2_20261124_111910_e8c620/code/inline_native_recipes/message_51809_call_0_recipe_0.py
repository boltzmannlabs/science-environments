# fixed position values must be INTS not strings, and "all" is not supported by this runner (protein_mpnn style).
# For light/antigen chains we pass fixed = all residues (list of ints). Rebuild with ints and explicit lists.
import json, os
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design'
meta=json.load(open(R+'/runs_w2/antibmpnn_inputs/meta.json'))
maps=json.load(open(R+'/prep/mapping_tables.json'))
SEQ3TO1={'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
d=R+'/runs_w2/antibmpnn_inputs/per_complex'
for cid,mm in meta.items():
    pdb=mm['pdb']; name=mm['name']; heavy=mm['heavy']; light=mm['light']; ag=mm['ag']
    # collect residue numbers per chain
    chains_res={}
    for line in open(pdb):
        if line.startswith('ATOM') and line[12:16].strip()=='CA':
            ch=line[21]
            chains_res.setdefault(ch,set()).add(int(line[22:26]))
    h3=set(mm['designable_h3_resseqs'])
    fixed={heavy:[x for x in sorted(chains_res.get(heavy,set())) if x not in h3],
           light:[x for x in sorted(chains_res.get(light,set()))]}
    if ag: fixed[ag]=[x for x in sorted(chains_res.get(ag,set()))]
    with open(f'{d}/{cid}.fixed.jsonl','w') as f: f.write(json.dumps({name: fixed})+"\n")
print('fixed jsonl rebuilt with int lists')
