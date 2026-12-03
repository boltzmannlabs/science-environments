#!/bin/bash
# W1_S1: DiffAb codesign_single H3 redesign on Tier A (75 complexes, K=1, seed 42)
# GPU stage: scheduler holds shared_gpu_stage.lock; this script MUST NOT re-acquire it.
set -uo pipefail
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design"
DIFFAB_REPO="/home/boltzmann10/Dileep_kumar/Rabies/design_setup/tool_repos/diffab"
PY="/home/boltzmann10/anaconda3/envs/diffab/bin/python"
OUT="$ROOT/runs_w1_v2/diffab_design"
CFG="$ROOT/work/diffab_cfg/codesign_single_h3.yml"
PILOT_LIST="${1:-}"
mkdir -p "$OUT"

cd "$DIFFAB_REPO" || exit 9

python3 - "$ROOT" "$OUT" "$CFG" "$PILOT_LIST" <<'PY' > "$ROOT/runs_w1_v2/driver.log" 2>&1
import json, os, subprocess, sys, time
ROOT, OUT, CFG, PILOT = sys.argv[1:5]
maps = json.load(open(os.path.join(ROOT, 'prep/mapping_tables.json')))
ids = [c for c in maps] if not PILOT else [l.strip() for l in open(PILOT) if l.strip()]
env = dict(os.environ)
# clear inherited agent python paths (execution-procedure lesson)
for k in ('PYTHONPATH', 'PYTHONHOME'):
    env.pop(k, None)
receipt = {'designed': [], 'failed': [], 'command_template': 'python design_pdb.py <pdb> --heavy H --light L -c CFG -o OUT -s 42 -b 1'}
for cid in ids:
    m = maps[cid]
    cid_out = os.path.join(OUT, cid)
    done_marker = os.path.join(cid_out, 'completed.json')
    if os.path.exists(done_marker):
        receipt['designed'].append({'complex_id': cid, 'skipped_already_done': True})
        continue
    pdb = m['pdb_path']
    # chains from complex id tokens: pdb_H_L_Ag
    toks = cid.split('_')
    heavy, light = toks[1], toks[2]
    os.makedirs(cid_out, exist_ok=True)
    t0 = time.time()
    r = subprocess.run(['/home/boltzmann10/anaconda3/envs/diffab/bin/python', 'design_pdb.py', pdb,
                        '--heavy', heavy, '--light', light, '-c', CFG, '-o', cid_out, '-s', '42', '-b', '1'],
                       cwd='/home/boltzmann10/Dileep_kumar/Rabies/design_setup/tool_repos/diffab',
                       capture_output=True, text=True, env=env, timeout=1200)
    el = time.time() - t0
    logp = os.path.join(cid_out, 'design.log')
    open(logp, 'w').write(r.stdout[-20000:] + '\n===STDERR===\n' + r.stderr[-20000:])
    if r.returncode == 0:
        json.dump({'complex_id': cid, 'rc': 0, 'seconds': el, 'log': logp}, open(done_marker, 'w'))
        receipt['designed'].append({'complex_id': cid, 'seconds': round(el, 1)})
    else:
        receipt['failed'].append({'complex_id': cid, 'rc': r.returncode, 'log': logp, 'stderr_tail': r.stderr[-500:]})
json.dump(receipt, open(os.path.join(ROOT, 'runs_w1_v2/design_receipt.json'), 'w'), indent=2)
print('designed', len(receipt['designed']), 'failed', len(receipt['failed']))
PY
RC=$?
tail -2 "$ROOT/runs_w1_v2/driver.log"
# manifest
python3 - "$ROOT" <<'PY2'
import json, os, hashlib
ROOT = os.environ.get('R', '/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design')
entries = []
base = os.path.join(ROOT, 'runs_w1_v2/diffab_design')
for cid in sorted(os.listdir(base)) if os.path.isdir(base) else []:
    d = os.path.join(base, cid)
    if not os.path.isdir(d): continue
    pdbs = []
    for root, _, files in os.walk(d):
        for f in files:
            if f.endswith('.pdb') and f != 'reference.pdb':
                p = os.path.join(root, f)
                pdbs.append({'path': p, 'bytes': os.path.getsize(p), 'sha256': hashlib.sha256(open(p,'rb').read()).hexdigest()})
    entries.append({'complex_id': cid, 'n_pdbs': len(pdbs), 'pdbs': pdbs[:5], 'completed': os.path.exists(os.path.join(d,'completed.json'))})
json.dump(entries, open(os.path.join(ROOT, 'runs_w1_v2/diffab_design_manifest.json'), 'w'), indent=2)
print('manifest entries', len(entries), 'with pdbs', sum(1 for e in entries if e['n_pdbs'] > 0))
PY2
exit $RC
