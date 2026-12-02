# ProteinMPNN treats fixed positions as 1-based ORDER indices per chain, not PDB numbers.
# Our PDBs use gapped IMGT-style numbering -> framework positions got masked (X) in the pilot output = INVALID.
# Rebuild fixed lists as ORDER indices.
import json, os
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design'
meta=json.load(open(R+'/runs_w2/antibmpnn_inputs/meta.json'))
d=R+'/runs_w2/antibmpnn_inputs/per_complex'
for cid,mm in meta.items():
    pdb=mm['pdb']; name=mm['name']; heavy=mm['heavy']; light=mm['light']; ag=mm['ag']
    order={ch:[] for ch in set([heavy,light]+([ag] if ag else []))}
    seen={ch:set() for ch in order}
    for line in open(pdb):
        if line.startswith('ATOM') and line[12:16].strip()=='CA':
            ch=line[21]
            if ch not in order: continue
            num=int(line[22:26])
            if num not in seen[ch]:
                seen[ch].add(num); order[ch].append(num)
    h3=set(mm['designable_h3_resseqs'])
    def idx_list(ch, exclude=None):
        return [i+1 for i,num in enumerate(order[ch]) if exclude is None or num not in exclude]
    fixed={heavy: idx_list(heavy, exclude=h3), light: idx_list(light)}
    if ag: fixed[ag]=idx_list(ag)
    with open(f'{d}/{cid}.fixed.jsonl','w') as f: f.write(json.dumps({name: fixed})+"\n")
print('fixed lists rebuilt as 1-based order indices')
