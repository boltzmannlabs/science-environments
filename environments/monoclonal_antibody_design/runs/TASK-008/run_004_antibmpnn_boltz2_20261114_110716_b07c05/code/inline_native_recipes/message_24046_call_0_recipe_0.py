import json, os
SRC='/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_008_egfr_scfv_design/run_002'
ev={'utc':__import__('time').strftime('%Y-%m-%dT%H:%M:%SZ',__import__('time').gmtime()),
 'event':'mask-binding proof (pre-independence, per user steering)','tool':'epitope_abgen local preprocessing',
 'doc_id':'6afb04eb9850a93adf684c8f',
 'note':'Ran unchanged build_platform_inference_feature.py with exact original request. Audit of feature tensor: design_mask == exactly builder windows H26-33/51-57/96-108, L27-32/50-52/89-97 (no framework leakage, anchors H22/H95/L23/L88 not designed); windows EXACTLY equal independent ANARCI-IMGT CDR sets of our own VH/VL (mask_binding_proof.json, 6/6 exact, sequence reconstruction verified); epitope 25/25 retained in tokens and epitope_mask after antigen crop 613->286; input binding via sha256 + N-term sequence match. Earlier apparent framework design was a local parse bug (strip(" 0"): 30->3,100->1). No task8 input bug; task9 2-residue shift NOT applicable here. Inference authorized to proceed per gates.'}
with open(f'{SRC}/inputs/execution_records/observable_events.jsonl','a') as f: f.write(json.dumps(ev)+'\n')
print('proof event recorded')
