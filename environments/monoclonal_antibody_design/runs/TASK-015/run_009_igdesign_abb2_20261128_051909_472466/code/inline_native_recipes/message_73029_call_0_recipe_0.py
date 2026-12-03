import json, hashlib, pandas as pd, datetime
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
PHASE=ROOT+'/alternatives_20261128T170632Z'; OUT=PHASE+'/results/il36r_results'; RAW=OUT+'/raw'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
a2=json.load(open(RAW+'/abb2_alt_scrmsd.json')); a3=json.load(open(RAW+'/abb3_alt_scrmsd.json'))
# best candidate per predictor (excluding native)
def best(a):
    cands={k:v['scrmsd_A'] for k,v in a['candidates'].items() if 'scrmsd_A' in v}
    return min(cands.items(),key=lambda kv:kv[1]['Fv'])
b2,b3=best(a2),best(a3)
metrics={'phase':'alternatives_20261128T170632Z','task_id':'task_015_il36r_igdesign_cdr_redesign',
 'lineage':'sequential alternatives experiment; prior five-file bundle and original ledger unchanged',
 'generated_at':datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds'),
 'calculator_checks':{'file':'research/calculator_checks.json','sha256':sha(PHASE+'/research/calculator_checks.json'),
   'rigid_test':'PASS (RMSD ~1e-14)','perturbation_test':'PASS (observed 0.37472211926528437 = analytic |d|/sqrt(N) 0.37472211926528526)','echo':'PASS'},
 'design_workflows':{
  'DESIGN_A':{'kind':'reselect from prior pools','new_generator_draws':0,'draws':0,'source_rows':{'hcdr3_100':100,'hcdr123_100':100,'antibmpnn_hcdr3':40,'antibmpnn_hcdr123':40},'unique_selected':16,'eligible':16,'evaluated':16,'direction':'CE/NLL lower-better (corrected from prior AntiBMPNN descending label)'},
  'DESIGN_B':{'kind':'new IgDesign inverse folding','new_generator_draws':24,'draws':24,'unique_hcdr3':24,'eligible_panel_members':5,'evaluated':5,'seed':101,'orders_x_pmpnn_x_lm':'4x6x1','temperature':0.8,'antigen_conditioning':'all (custom epitope branch blocked: igdesign.structure_utils.crop absent)'},
  'DESIGN_C':{'kind':'conservative restricted-mutation optimization','new_generator_draws':0,'eligible':1,'evaluated':1,'label':'optimization_not_denovo'}},
 'panel':{'total':len(json.load(open(RAW+'/alt_panel.json'))),'native':1,'candidates':22,'ceiling':'24 distinct + native (respected)'},
 'predictors':{
  'ABB2':{'reference':'experimental 6U6U Fv VH119/VL108','atoms':'N,CA,C,O','alignment':'single framework Kabsch','native_gate':'PASS','native_fv_A':a2['native_control']['scrmsd_A']['Fv'],
          'best_candidate':{'id':b2[0],'fv_A':b2[1]['Fv'],'hcdr3_A':b2[1]['HCDR3']},'all':a2['candidates']},
  'ABB3':{'reference':'experimental 6U6U Fv VH119/VL108','atoms':'N,CA,C,O','alignment':'single framework Kabsch','native_gate':'PASS','native_fv_A':a3['native_control']['scrmsd_A']['Fv'],
          'best_candidate':{'id':b3[0],'fv_A':b3[1]['Fv'],'hcdr3_A':b3[1]['HCDR3']},'all':a3['candidates']}},
 'prior_comparison':{'prior_native_fv_A':0.4611,'prior_best_candidate_fv_A':0.5210,'prior_route':'prior ABB2 panel; valid negative retained',
   'new_best_abb2_fv_A':b2[1]['Fv'],'new_best_abb3_fv_A':b3[1]['Fv'],
   'improvement_over_prior_best_abb2':0.5210-b2[1]['Fv'],'improvement_over_native_abb2':a2['native_control']['scrmsd_A']['Fv']-b2[1]['Fv']},
 'traceability_deviation':{'EVAL_ABB2':'Scorer label patch changed artifact bytes after validation; numeric values verified identical by deterministic re-scoring. Current file is authoritative for the bundle; ledger evidence hash refers to superseded bytes. Not a scientific change.'},
 'external_blocker':{'Boltz2':'13 original jobs accepted/unknown; no resubmission/cancel/indefinite wait; values UNAVAILABLE'},
 'unavailable':{'ABB3-LM':'ProtT5 weights network-blocked','custom_epitope_conditioning':'igdesign.structure_utils.crop absent at 70431eef','experimental_affinity':'not applicable'},
 'no_predictor_averaging':True,'no_affinity_claim':True}
open(OUT+'/metrics.json','w').write(json.dumps(metrics,indent=2)+'\n')
print('metrics sha',sha(OUT+'/metrics.json')[:12])
print('best ABB2',b2[0],b2[1]['Fv'],'best ABB3',b3[0],b3[1]['Fv'])
