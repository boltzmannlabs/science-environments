import csv, hashlib, json, os, time
ENV='/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design'
T='task_008_egfr_scfv_design'; SRC=f'{ENV}/src/{T}/run_002'; RES=f'{ENV}/results/{T}/run_002'
now=time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime())
# 1) observable events
evs=[
 {'utc':now,'event':'local same-method execution (gated)','tool':'epitope_abgen local replica','doc_id':'6afb04eb9850a93adf684c8f',
  'note':'proc_9e0f0c0bc380 exit 0; run_core_tool+validate_generated_outputs PASS 4 samples; results.zip 283250 B; EXCLUSIVE flock held 21:33:41-21:35:36Z; seed lineage 2026-2029 (base seed 2026, 4 samples).'},
 {'utc':now,'event':'ORIGINAL gates applied -> zero accepted (bounded negative result)','tool':'epitope_abgen local outputs',
  'note':'G-A binding PASS (H/L sequences == reference; 25/25 epitope in complex), G-B retention PASS, UNK only in CDR windows PASS, framework CA RMSD 0.55-2.55 A (3/4 pass <2.0; sample002 2.55/2.42 FAIL); HARD connectivity gate on true peptide bonds FAILS in ALL 4 samples: 3-19 out-of-range CA-CA (up to 15 A) all INSIDE designed CDR windows; framework/antigen bonds intact (few marginal 5.0-5.2 A); CDR-antigen clashes 0.32-2.02 A. 0/4 accepted -> downstream AntiBMPNN sequencing + Boltz2 evaluation NOT executed (original contract: void outputs documented, not sequenced). Evidence: original_gates_validation.json + corrected_connectivity_validation.json + mask_binding_proof.json under inputs/execution_records/raw/epitope_local_v1/.'},
]
with open(f'{SRC}/inputs/execution_records/observable_events.jsonl','a') as f:
    for e in evs: f.write(json.dumps(e)+'\n')
# 2) agent log + execution summary
with open(f'{SRC}/logs/agent_scientist_log.md','a') as f:
    f.write(f'''
- {now} Mask-binding proof (user-mandated, pre-inference): design windows H26-33/51-57/96-108,
  L27-32/50-52/89-97 EXACTLY equal independent ANARCI-IMGT CDR sets of our own VH/VL (6/6);
  epitope 25/25 retained after crop; no framework leakage; input binding by sha256 + sequence.
  task9 2-residue shift NOT applicable to task8 inputs. mask_binding_proof.json saved.
- 21:33:41-21:35:36Z Local same-method execution (driver proc_9e0f0c0bc380, exit 0): unchanged
  tool, exact original payload (seed 2026, 4 samples, max_tokens 416), EXCLUSIVE flock.
  Generation report PASS 4 samples, finite coords, zip 283250 B.
- {now} ORIGINAL acceptance gates on native outputs: binding/retention/mask-placement PASS;
  framework RMSD 0.55-2.55 A; HARD peptide-bond connectivity FAILS inside designed CDRs in
  all 4 samples (worst 15 A; format-omission junctions excluded). 0/4 accepted. Bounded
  negative result recorded; downstream stages NOT executed per original contract. Remote doc
  remains primary source and outcome_unknown.
''')
# 3) tool_details C03
tdp=f'{SRC}/inputs/execution_records/tool_details.json'
td=json.load(open(tdp))
td['C03']={'tool':'epitope_abgen local replica (same method, same checkpoint)','source':'/home/boltzmann10/agent_sci_boltpro_errors_tools/epitope_abgen unchanged; driver run_002/code/local_epitope_run.py',
 'lineage':'fallback execution of remote doc 6afb04eb9850a93adf684c8f (still outcome_unknown; reader2 polling)',
 'inputs':{'antigen':'run_001/inputs/shared/antigen_egfr.pdb (sha256 b647f479...)','antibody':'run_001/inputs/shared/antibody_hl.pdb (sha256 1964ddbd...)','epitope':'25 residues, exact retention proven','mask':'all_cdrs; windows == independent ANARCI-IMGT (mask_binding_proof.json)'},
 'parameters':{'samples_per_task':4,'seed':2026,'max_tokens':416,'min_finite_coordinate_rate':'tool default 1.0'},
 'outputs':{'generation_report':'PASS 4 samples','native':'inputs/execution_records/raw/epitope_local_v1/output/ + input/results.zip','driver_log':'raw/epitope_local_v1/driver.log'},
 'validation':{'binding':'PASS','epitope_retention':'PASS 25/25','mask_placement':'PASS (UNK only in CDR windows)','framework_ca_rmsd_A':[0.548,1.366,1.616,2.553],'hard_connectivity':'FAIL all 4 samples (3-19 bad CDR-internal CA bonds, up to 15 A)','accepted':0},
 'outcome':'bounded negative result: 0/4 samples pass original geometry gates; downstream sequencing/evaluation not executed; same qualitative CDR-geometry defect family as agcdr_diff voids and task9 observations'}
json.dump(td,open(tdp,'w'),indent=2)
# 4) run.json stage update
rj=f'{RES}/run.json'
d=json.load(open(rj))
for st in d['stages']:
    if st['purpose']=='CDR regeneration via epitope_abgen (pivot)':
        st['state']='pending_remote (primary) + local replica executed: 0/4 accepted (original gates)'
        st['local_execution']={'when':'2026-11-16T21:33:41Z','driver':'proc_9e0f0c0bc380 exit 0','gates':'original_gates_validation.json + corrected_connectivity_validation.json','accepted_samples':0,
                               'note':'hard connectivity gate fails inside designed CDRs in all samples; bounded negative result; downstream not executed'}
d['outcome']['conclusion']='No usable regeneration output: agcdr_diff void x2 (remote), epitope_abgen remote pending (outcome_unknown), epitope_abgen local replica 0/4 accepted under original geometry gates (CDR-internal chain breaks up to 15 A). No scientific claims; run_001/run_003 conclusions unaffected.'
d['outcome']['next_action']='Remote doc 6afb04eb9850a93adf684c8f remains primary; reader2 polls. If it ever delivers, apply the SAME original gates before any downstream stage. Local lane closed unless a fixed tool version is provided (no retry under unchanged model: defect is systematic, 4/4 seeds).'
json.dump(d,open(rj,'w'),indent=2)
# 5) report.md append
with open(f'{RES}/report.md','a') as f:
    f.write('''
## Local same-method replica (2026-11-16 21:33Z, after remote stayed pending 8h+)

Executed the unchanged platform tool locally with the exact original inputs and parameters
(EXCLUSIVE GPU lock; seed 2026; 4 samples; max_tokens 416). Pre-inference proof: design
windows equal independent ANARCI-IMGT CDR sets of our own VH/VL (6/6 exact); epitope 25/25
retained after antigen crop; no framework residues designed (mask_binding_proof.json).

Result: generation completed (report PASS, finite coordinates) but the ORIGINAL acceptance
gates rejected all 4 samples: framework CA RMSD 0.55-2.55 A (borderline pass), but peptide
bond connectivity fails inside the designed CDRs in every sample (3-19 out-of-range CA-CA
distances per chain, up to 15 A; framework and antigen chains intact; CDR-antigen clashes
0.32-2.02 A). Finite output was not treated as quality proof. Zero candidates accepted ->
AntiBMPNN sequencing and Boltz2 evaluation were NOT executed (documented non-execution, not
a relabel). Evidence: raw/epitope_local_v1/{driver.log, output/, results.zip,
original_gates_validation.json, corrected_connectivity_validation.json}.
The remote doc stays the primary source; its outcome remains unknown.
''')
# 6) inventories refresh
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
print('run_002 records updated with bounded negative result')
