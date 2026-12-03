#!/bin/bash
# W2_S1: AntiBMPNN fixed-backbone H3 redesign for all 75 Tier A complexes (K=1, seed 42)
# CPU/GPU-light (proteinmpnn-class). Scheduler holds GPU lock if flagged gpu.
set -uo pipefail
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design"
OUT="$ROOT/runs_w2/antibmpnn_design"
mkdir -p "$OUT"
python3 - "$ROOT" "$OUT" <<'PY' > "$OUT/driver.log" 2>&1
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
PY
RC=$?
tail -1 "$OUT/driver.log"
# manifest
python3 - "$ROOT" <<'PY2'
import json, os, glob, hashlib
ROOT = '/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design'
entries=[]
base=os.path.join(ROOT,'runs_w2/antibmpnn_design')
for cid in sorted(os.listdir(base)):
    d=os.path.join(base,cid)
    if not os.path.isdir(d): continue
    fas=glob.glob(os.path.join(d,'seqs','*.fa'))
    entries.append({'complex_id':cid,'n_fa':len(fas),'completed':os.path.exists(os.path.join(d,'completed.json')),
                    'fa_sha256':[hashlib.sha256(open(f,'rb').read()).hexdigest() for f in fas[:2]]})
json.dump(entries, open(os.path.join(ROOT,'runs_w2/antibmpnn_design_manifest.json'),'w'), indent=2)
print('manifest entries', len(entries), 'with fa', sum(1 for e in entries if e['n_fa']>0))
PY2
exit $RC
