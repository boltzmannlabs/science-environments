# KEY INSIGHT: parse_PDB_biounits FILLS GAPS: it iterates resn from min to max, inserting GAP residues (X, nan)
# for missing numbers. So designed seq length = max_resn - min_resn + 1 (215 for H: 199 residues + 16 gap-filled),
# and fixed positions refer to this ORDER INDEX INCLUDING gap fills.
# So my fixed indices must be order indices in the GAP-FILLED sequence, not in the compact residue list!
# Rebuild using the tool's own parser semantics: order = sorted range of resseq (with icode suffix as tie).
import json, os
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design'
meta=json.load(open(R+'/runs_w2/antibmpnn_inputs/meta.json'))
d=R+'/runs_w2/antibmpnn_inputs/per_complex'
def chain_order(pdb, chain):
    """Return list of (resseq_int, icode) in file order, deduped, mimicking gap-fill layout."""
    seen=[]; keys=set()
    for line in open(pdb):
        if line.startswith('ATOM') and line[12:16].strip()=='CA' and line[21]==chain:
            key=(int(line[22:26]), line[26].strip())
            if key not in keys:
                keys.add(key); seen.append(key)
    lo=min(k[0] for k in seen); hi=max(k[0] for k in seen)
    # gap-filled layout: for each resseq from lo..hi, all icodes present (sorted), or one GAP if missing
    present={}
    for k in seen: present.setdefault(k[0],[]).append(k[1])
    order=[]
    for r in range(lo,hi+1):
        ics=present.get(r)
        if ics is None: order.append(None)  # gap residue
        else:
            for ic in sorted(ics): order.append((r,ic))
    return order
n_ok=0
for cid,mm in meta.items():
    pdb=mm['pdb']; name=mm['name']; heavy=mm['heavy']; light=mm['light']; ag=mm['ag']
    h3=set(mm['designable_h3_resseqs'])
    def fixed_idx(chain, exclude_resseqs=None):
        order=chain_order(pdb, chain)
        out=[]
        for i,k in enumerate(order):
            if k is None: out.append(i+1)  # gap: keep fixed
            elif exclude_resseqs is None or k[0] not in exclude_resseqs: out.append(i+1)
        return out
    fx={heavy: fixed_idx(heavy, h3), light: fixed_idx(light)}
    if ag: fx[ag]=fixed_idx(ag)
    with open(f'{d}/{cid}.fixed.jsonl','w') as f: f.write(json.dumps({name: fx})+"\n")
    n_ok+=1
print('rebuilt gap-aware fixed indices for', n_ok)
