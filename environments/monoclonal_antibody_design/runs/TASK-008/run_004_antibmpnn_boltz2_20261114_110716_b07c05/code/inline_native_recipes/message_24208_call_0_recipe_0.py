import csv, hashlib, json, os, time
ENV='/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design'
T='task_008_egfr_scfv_design'; SRC=f'{ENV}/src/{T}/run_002'; RES=f'{ENV}/results/{T}/run_002'
now=time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime())
evs=[
 {'utc':now,'event':'v1 reclassified: partial-context preprocessing deviation','tool':'epitope_abgen local v1',
  'note':'Root audit task8_local_epitope_output_audit.json: 0/4 binding; generator crop_batch_tokens(512->416) dropped H1-25/H34-41 from MODEL TOKENS (193/226 Ab). v1 outputs + gates preserved as partial-context diagnostics; its negative verdict confounded by incomplete conditioning, superseded by v2.'},
 {'utc':now,'event':'v2 input-preparation correction verified in source','tool':'epitope_abgen builder/generator source',
  'note':'build_platform_inference_feature.py line 766+803: builder crops ANTIGEN to max_feature_tokens (antibody always fully retained); main.py line 305 forwards max_feature_tokens (supported parameter, default 512 per line 369). With max_feature_tokens=416: 226Ab+190Ag=416; generator crop_batch_tokens becomes no-op (smoke line 264).'},
 {'utc':'2026-11-16T22:00:36Z','event':'v2 preflight retention assertions PASS (pre-inference)','tool':'local_epitope_run_v2.py phase A',
  'note':'416 tokens: H 119/119, L 107/107, epitope 25/25, design_mask == proven CDR windows (46 positions), antigen context cropped 286->190 (epitope mandatory). Model execution authorized only after this gate.'},
 {'utc':'2026-11-16T22:02:29Z','event':'v2 generation + post-generation assertions PASS','tool':'epitope_abgen local v2 (proc_d53babd57f4b, EXCLUSIVE flock 22:00:36-22:02:29Z)',
  'note':'run_core_tool+validate PASS 4 samples; saved output PT residue_keys: H 119/119 + L 107/107 + 25/25 epitope + exact mask (ALL_PASS x4); PDBs complete 119/107/190. Full antibody conditioning preserved end-to-end. Single recorded deviation vs v1: max_feature_tokens=416 (local v2 lineage; not literal remote payload equivalence).'},
 {'utc':now,'event':'v2 ORIGINAL gates -> genuine bounded negative result (0/4 accepted)','tool':'original geometry gates',
  'note':'With complete conditioning: binding PASS, retention 25/25 PASS, UNK-only-in-CDR PASS, framework CA RMSD H/L 0.52-2.59 A (sample002 fails <2.0; others pass); HARD true-peptide-bond connectivity FAILS all 4 samples: 12-23 out-of-range CA-CA per sample, all but 3 marginal bonds INSIDE designed CDR windows (worst 10.9 A); framework outside CDRs intact; CDR-antigen clashes 0.75-2.29 A. Input confound removed -> defect is model geometry in designed CDRs, same family as agcdr_diff voids. Downstream AntiBMPNN sequencing + Boltz2 evaluation NOT executed (0 accepted). Evidence: raw/epitope_local_v2/{preflight/, output/, post_generation_assertions.json, original_gates_validation_v2.json, corrected_connectivity_validation_v2.json, driver.log}.'},
]
with open(f'{SRC}/inputs/execution_records/observable_events.jsonl','a') as f:
    for e in evs: f.write(json.dumps(e)+'\n')
with open(f'{SRC}/logs/agent_scientist_log.md','a') as f:
    f.write(f'''
- {now} Root audit reclassified v1 as partial-context deviation (generator 512->416 crop removed
  H1-25/H34-41 from model tokens; 193/226 Ab). v2 built per supervisor: supported parameter
  max_feature_tokens=416 (source-verified: builder crops antigen, keeps full antibody; generator
  crop becomes no-op). Preflight assertions PASS BEFORE model execution (226 Ab + 25/25 epitope
  + exact mask). Generation under EXCLUSIVE flock 22:00:36-22:02:29Z; post-generation PT/PDB
  assertions PASS x4 (complete conditioning end-to-end).
- {now} ORIGINAL gates on v2: genuine bounded negative result. Framework RMSD 0.52-2.59 A
  (3/4 pass), but true-peptide-bond connectivity fails inside designed CDRs in all 4 samples
  (12-23 bad bonds, worst 10.9 A; framework outside CDRs intact); clashes 0.75-2.29 A.
  0/4 accepted -> downstream NOT executed. Remote doc remains primary/outcome_unknown.
''')
tdp=f'{SRC}/inputs/execution_records/tool_details.json'
td=json.load(open(tdp))
td['C03']['superseded_by']='C04 (v1 framework loss traced to generator token crop; partial-context deviation)'
td['C04']={'tool':'epitope_abgen local replica v2 (input-preparation correction)','source':'unchanged tool/checkpoint; driver run_002/code/local_epitope_run_v2.py',
 'lineage':'local v2 fallback of remote doc 6afb04eb9850a93adf684c8f (outcome_unknown); recorded deviation: max_feature_tokens=416 vs default 512; NOT literal remote payload equivalence',
 'inputs':'same original bytes (antigen sha256 b647f479..., antibody sha256 1964ddbd...); 25-res epitope; all_cdrs mask == ANARCI-IMGT-proven windows',
 'conditioning_proof':{'preflight':'226 Ab + 25/25 epitope + 46 design positions == windows; 416 tokens','post_generation':'ALL_PASS x4 (PT residue_keys + complete PDBs 119/107/190)'},
 'validation':{'binding':'PASS','retention':'PASS 25/25','mask_placement':'PASS','framework_ca_rmsd_A':{'H':[1.412,1.399,2.585,0.517],'L':[1.484,1.06,2.262,0.503],'threshold_2.0A':'3/4 pass (sample002 fail)'},
   'hard_true_bond_connectivity':'FAIL all 4: 12-23 out-of-range CA-CA, all but 3 marginal INSIDE designed CDRs (worst 10.9 A)','cdr_antigen_clash_A':[0.78,0.75,1.13,2.29],'accepted':0},
 'outcome':'genuine bounded negative result after complete input conditioning: designed-CDR geometry defect persists (4/4 seeds); downstream not executed; local lane closed absent a fixed tool version'}
json.dump(td,open(tdp,'w'),indent=2)
rj=f'{RES}/run.json'
d=json.load(open(rj))
for st in d['stages']:
    if st.get('local_execution'):
        st['state']='pending_remote (primary); local v1 superseded (partial-context), local v2 complete-conditioning: 0/4 accepted (original gates)'
        st['local_execution']={'v1':'superseded: generator 512->416 crop dropped 33 Ab framework residues from model tokens (partial-context deviation, preserved)','v2':'max_feature_tokens=416; full 226 Ab + 25/25 epitope conditioning asserted pre+post generation; driver proc_d53babd57f4b; 0/4 accepted (framework RMSD 0.52-2.59 A; CDR-internal chain breaks up to 10.9 A)','accepted_samples':0,'downstream':'not executed (0 accepted)',
                               'note':'genuine bounded negative result: designed-CDR geometry defect with complete conditioning; no retry under unchanged model'}
d['outcome']['conclusion']='No usable regeneration output: agcdr_diff void x2 (remote); epitope_abgen remote pending (outcome_unknown); local v1 superseded (partial-context preprocessing deviation); local v2 with complete conditioning (226 Ab + 25/25 epitope, asserted pre+post) 0/4 accepted under original geometry gates (CDR-internal chain breaks up to 10.9 A, framework intact outside CDRs). No scientific claims; run_001/run_003 conclusions unaffected.'
d['outcome']['next_action']='Remote doc 6afb04eb9850a93adf684c8f remains primary; reader2 polls (404=unknown). If it delivers, apply the SAME original gates. Local lane closed: geometry defect systematic across 8 seeds (v1+v2), absent a fixed tool version.'
json.dump(d,open(rj,'w'),indent=2)
with open(f'{RES}/report.md','a') as f:
    f.write('''
## v2 input-preparation correction (2026-11-16 22:00Z) and final local verdict

Root audit showed the v1 replica was confounded: the generator's 512->416 token crop removed
33 antibody framework residues (H1-25, H34-41) from MODEL TOKENS before generation. v2 rebuilt
the input with the tool's supported max_feature_tokens=416 (source-verified: the builder keeps
the full antibody and crops antigen context; the generator crop becomes a no-op). HARD
assertions ran BEFORE model execution (all 226 antibody residues, all 25 epitope residues,
design mask exactly the ANARCI-IMGT-proven windows) and again on the saved outputs (ALL_PASS
x4; complete PDBs 119/107/190). Single recorded deviation vs the remote payload:
max_feature_tokens 512->416; local-vs-remote lineage kept explicit.

With complete conditioning the original gates still yield a genuine bounded negative result:
framework CA RMSD 0.52-2.59 A (3/4 pass <2.0), but true-peptide-bond connectivity fails inside
the designed CDRs in all 4 samples (12-23 out-of-range CA-CA per sample, up to 10.9 A;
framework outside the CDRs intact; CDR-antigen clashes 0.75-2.29 A). 0/4 candidates accepted;
AntiBMPNN sequencing and Boltz2 evaluation were NOT executed. The designed-CDR geometry defect
is systematic (8 seeds across v1/v2, same family as the agcdr_diff voids). Remote doc
6afb04eb9850a93adf684c8f remains the primary source, outcome unknown.
Evidence: raw/epitope_local_v2/{preflight/, output/, post_generation_assertions.json,
original_gates_validation_v2.json, corrected_connectivity_validation_v2.json, driver.log}.
''')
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
print('v2 records complete')
