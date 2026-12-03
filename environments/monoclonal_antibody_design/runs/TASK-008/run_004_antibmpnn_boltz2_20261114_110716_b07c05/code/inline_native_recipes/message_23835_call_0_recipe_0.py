import csv, hashlib, json, os
ENV='/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design'
T='task_008_egfr_scfv_design'; SRC=f'{ENV}/src/{T}/run_002'; RES=f'{ENV}/results/{T}/run_002'
# readiness review event
ev={'utc':'2026-11-16T21:05:00Z','event':'readiness review (CPU-only, no inference)','tool':'epitope_abgen local replica','doc_id':'6afb04eb9850a93adf684c8f',
    'note':'Bound original payload to local files (hashes match receipts); verified chain IDs, all_cdrs mask, 25-residue epitope == recomputed 5A interface in renumbered file space (set equality), token gate 226+25<=416; artifacts present (1.86GB checkpoint, inference.json, generator+builder). Only gap: commons/nodeapi_commons.py absent -> resolved in plan by calling run_core_tool directly (local-file shortcut). LOCAL_EXECUTION_PLAN.md v1.0 written; execution blocked on supervisor gate G1 (task_009 runtime proof) + G2 (remote still 404). No inference/GPU/submission performed.'}
with open(f'{SRC}/inputs/execution_records/observable_events.jsonl','a') as f: f.write(json.dumps(ev)+'\n')
# append agent log
with open(f'{SRC}/logs/agent_scientist_log.md','a') as f:
    f.write('''- 21:0xZ CPU-only readiness review for the original epitope_abgen workflow (no inference,
  no GPU, no submissions). Payload-to-file binding verified against receipts (hashes match);
  chain IDs H/L/A verified; mask all_cdrs; epitope list verified equal to the recomputed 5 A
  interface in the renumbered antigen numbering; token budget 226+25 <= 416. Local tool copy
  complete except commons/nodeapi_commons.py (platform upload plumbing) — plan resolves it by
  calling run_core_tool directly (local-file shortcut), zero tool modifications.
  LOCAL_EXECUTION_PLAN.md v1.0 written with gates G1-G6; execution awaits supervisor
  confirmation of the shared runtime (task_009 attempt) and remote doc still 404.
''')
# refresh inventories (now include plan file)
def sha(p):
    h=hashlib.sha256()
    with open(p,'rb') as f:
        for b in iter(lambda:f.read(1<<20),b''): h.update(b)
    return h.hexdigest()
def inv(root):
    out=[]
    for dp,_,fns in os.walk(root):
        for fn in fns:
            p=os.path.join(dp,fn); out.append((os.path.relpath(p,ENV),sha(p),os.path.getsize(p)))
    return sorted(out)
with open(f'{SRC}/inputs/saved_artifacts.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['path_relative_to_env','sha256','bytes'])
    for r in inv(SRC): w.writerow(r)
with open(f'{SRC}/inputs/execution_records/run_files.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['path_relative_to_env','sha256','bytes'])
    for r in inv(SRC)+inv(RES): w.writerow(r)
# tool_details C02 readiness block
tdp=f'{SRC}/inputs/execution_records/tool_details.json'
td=json.load(open(tdp))
td['C02']['local_replica_readiness']={
 'plan':'@src/LOCAL_EXECUTION_PLAN.md v1.0',
 'status':'prepared_not_executed',
 'gates':'G1 supervisor runtime confirmation; G2 remote doc still 404; G3 exclusive flock; G4 GPU free; G5 tool gates PASS; G6 geometry verification before downstream',
 'verified_bindings':{'input hashes':'match remote receipts','chains':'H/L + A','mask':'all_cdrs','epitope':'set-equal to recomputed 5A interface (renumbered space)','token_budget':'226+25<=416'},
 'missing_binding':'commons/nodeapi_commons.py (non-scientific platform plumbing) — bypassed by direct run_core_tool call in driver'}
json.dump(td,open(tdp,'w'),indent=2)
print('records updated; plan inventoried')
