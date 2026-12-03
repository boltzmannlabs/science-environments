# Two complexes share one PDB (3wkm H,L,A and I,M,B) - both legitimately distinct complexes of same entry.
# Keep both: per-complex files keyed by full complex id instead of pdb name.
import json, os
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design'
d=R+'/runs_w2/antibmpnn_inputs'
maps=json.load(open(R+'/prep/mapping_tables.json'))
fix=[json.loads(l) for l in open(d+'/fixed_positions.jsonl')]
ch=[json.loads(l) for l in open(d+'/chain_id.jsonl')]
fixmap={e['pdb']: e for e in fix}
chmap={e['pdb']: e for e in ch}
os.makedirs(d+'/per_complex', exist_ok=True)
# clear stale
for f in os.listdir(d+'/per_complex'): os.remove(os.path.join(d+'/per_complex',f))
count=0
for cid, m in maps.items():
    base=os.path.basename(m['pdb_path'])
    fe=fixmap[base]; ce=chmap[base]
    name=base[:-4]
    # reuse the original entry but re-key if needed: entries keyed by pdb name; when shared, both complexes
    # have identical fixed sets only if same chains — not true here (H/L vs I/M). Rebuild per complex from map:
    toks=cid.split('_'); heavy=toks[1]; light=toks[2]; ag=toks[3] if len(toks)>3 else None
    fixed=fe['fixed']
    entry_fix={name: fixed}
    entry_ch={name: ce['chains']}
    # but the fixed dict for the OTHER complex's chains might be missing; ensure chain keys exist
    # (fixed dict contains this complex's chains only when built per complex — verify)
    ok = heavy in fixed and (light in fixed) and (ag is None or ag in fixed)
    with open(f'{d}/per_complex/{cid}.fixed.jsonl','w') as f: f.write(json.dumps(entry_fix)+"\n")
    with open(f'{d}/per_complex/{cid}.chains.jsonl','w') as f: f.write(json.dumps(entry_ch)+"\n")
    if not ok: print('WARN chains missing for', cid, list(fixed.keys()))
    count+=1
print('per-complex files:', count)
