import json, os, subprocess, sys
ROOT, OUT = sys.argv[1], sys.argv[2]
meta = json.load(open(os.path.join(ROOT, 'runs_w2/antibmpnn_inputs/meta.json')))
env = dict(os.environ)
for k in ('PYTHONPATH','PYTHONHOME'): env.pop(k, None)
receipt = {'designed': [], 'failed': []}
for cid, mm in meta.items():
    done = os.path.join(OUT, cid, 'completed.json')
    if os.path.exists(done):
        receipt['designed'].append({'complex_id': cid, 'skipped': True}); continue
    os.makedirs(os.path.join(OUT, cid), exist_ok=True)
    cmd = ['/home/boltzmann10/anaconda3/envs/abmpnn_gpu/bin/python', 'Running_AntiBMPNN_run.py',
           '--pdb_path', mm['pdb'], '--pdb_path_chains', mm['heavy'],
           '--chain_id_jsonl', os.path.join(ROOT, f'runs_w2/antibmpnn_inputs/per_complex/{cid}.chains.jsonl'),
           '--fixed_positions_jsonl', os.path.join(ROOT, f'runs_w2/antibmpnn_inputs/per_complex/{cid}.fixed.jsonl'),
           '--out_folder', os.path.join(OUT, cid),
           '--num_seq_per_target', '1', '--batch_size', '1', '--seed', '42',
           '--path_to_model_weights', '/home/boltzmann10/agent_sci_boltpro_errors_tools/antibmpnn_model_weights',
           '--model_name', 'antibmpnn_020']
    r = subprocess.run(cmd, cwd='/home/boltzmann10/agent_sci_boltpro_errors_tools/antibmpnn',
                       capture_output=True, text=True, env=env, timeout=900)
    open(os.path.join(OUT, cid, 'run.log'), 'w').write(r.stdout[-15000:] + '\n===STDERR===\n' + r.stderr[-5000:])
    if r.returncode == 0:
        json.dump({'complex_id': cid, 'rc': 0}, open(done, 'w'))
        receipt['designed'].append({'complex_id': cid})
    else:
        receipt['failed'].append({'complex_id': cid, 'rc': r.returncode, 'stderr_tail': r.stderr[-300:]})
json.dump(receipt, open(os.path.join(OUT, 'design_receipt.json'), 'w'), indent=2)
print('designed', len(receipt['designed']), 'failed', len(receipt['failed']))
