# The runner keeps ONLY THE LAST jsonl line (loop overwrites dict). Split per-complex files for the pilot,
# then generate one combined run per complex (or single-line file per run).
import json
d='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/runs_w2/antibmpnn_inputs'
fix=[json.loads(l) for l in open(d+'/fixed_positions_mpnn.jsonl')]
ch=[json.loads(l) for l in open(d+'/chain_id_mpnn.jsonl')]
fixmap={list(e.keys())[0]: e for e in fix}
chmap={list(e.keys())[0]: e for e in ch}
import os
os.makedirs(d+'/per_complex', exist_ok=True)
for name in fixmap:
    with open(f'{d}/per_complex/{name}.fixed.jsonl','w') as f: f.write(json.dumps(fixmap[name])+"\n")
    with open(f'{d}/per_complex/{name}.chains.jsonl','w') as f: f.write(json.dumps(chmap[name])+"\n")
print('per-complex files written:', len(fixmap))
