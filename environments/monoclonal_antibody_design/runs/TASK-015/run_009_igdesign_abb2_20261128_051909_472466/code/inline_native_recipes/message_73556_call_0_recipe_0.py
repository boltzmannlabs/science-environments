import json, hashlib, datetime
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
PHASE=ROOT+'/alternatives_20261128T170632Z'; VB=PHASE+'/results/il36r_results_v3b'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
ds=['designed_sequences.fasta','shortlist.csv','metrics.json','benchmark_comparison.csv','report.md']
rec={'phase':'alternatives_20261128T170632Z','status':'complete',
 'task_id':'task_015_il36r_igdesign_cdr_redesign','task_root':ROOT,'phase_root':PHASE,
 'bundle_dir':'results/il36r_results_v3b',
 'bundle_hashes':{d:sha(VB+'/'+d) for d in ds},
 'workflow_ids':['DESIGN_A','DESIGN_B','DESIGN_C','EVAL_ABB2','EVAL_ABB3'],
 'workflow_design_count':3,
 'new_stage_ids':['V3_PREP','V3_DESIGNS','V3_E2_SCOPED','V3_ABB2','V3_ABB3','V3_PACKAGE_SCOPED'],
 'native_review_run_id':'sa-0-868b410b',
 'review_parent_run_ids':{'coordinator':'sa-0-d745e989','entry':'sa-0-64bd0281'},
 'ledger_check_complete':True,
 'lineage':'sequential alternatives phase; original bundle and ledger preserved; v3 metric-correction then v3b scoped-E2 correction; authentic v3 bytes archived',
 'scientific_outcome':{'DESIGN_A':'16 distinct reselected from preserved pools; 0 new draws; corrected CE/NLL lower-better',
   'DESIGN_B':'24 genuine new IgDesign draws (seed 101, 4x6x1, temp 0.8); 24 distinct HCDR3; custom epitope conditioning blocked (crop absent)',
   'DESIGN_C':'1 conservative restriction variant; parent-aware optimization',
   'native_gates':{'ABB2':'PASS','ABB3':'PASS'},
   'abb2_best_new_fv_A':0.4794,'abb2_native_fv_A':0.4611,'abb3_best_new_fv_A':0.6597,'abb3_native_fv_A':0.6548,
   'result':'honest negative: no new design improves on native whole-Fv under either predictor; new best ABB2 is closer than prior best candidate 0.5210'},
 'partial_or_unavailable':{'Boltz2':'13 original accepted/unknown jobs; no resubmission/cancel; UNAVAILABLE not zero',
   'ABB3-LM':'ProtT5 weights network-blocked','custom_epitope_conditioning':'igdesign.structure_utils.crop absent at 70431eef'},
 'finding_dispositions':{'incorporated':27,'conflict_resolved':1},
 'errata':{'FRV3B-10':'v3 -> v3b relative-file alias formally declared; authentic v3 bytes preserved in research/before_v3b_alias_20261128T180925Z/',
   'FRV-E2-01':'numeric AAR added; FRV scope bug fixed in e2_aar_scoped_v2.json with per-mask denominators 12/28'},
 'created_at':datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds'),
 'note':'Operator completion record supplementing, not replacing, native ledger evidence.'}
p=PHASE+'/PHASE_COMPLETE.json'; open(p,'w').write(json.dumps(rec,indent=2)+'\n')
print('PHASE_COMPLETE.json written, sha',sha(p))
print(json.dumps({k:rec[k] for k in ['phase','status','bundle_dir','workflow_ids','new_stage_ids','native_review_run_id']},indent=2))
