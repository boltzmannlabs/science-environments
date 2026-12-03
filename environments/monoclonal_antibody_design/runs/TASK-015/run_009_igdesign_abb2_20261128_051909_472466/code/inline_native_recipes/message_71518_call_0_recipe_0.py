import json, hashlib, os
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
OUT=ROOT+'/results/il36r_results'; RAW=OUT+'/raw'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
abb2=json.load(open(RAW+'/abb2_scrmsd.json'))
aar={}
for tag in ['hcdr3_1shot','hcdr3_100','hcdr123_1shot','hcdr123_100']:
    d=json.load(open(RAW+f'/{tag}_aar.json'))
    aar[tag]={'budget':d['budget'],'n_samples':d['n_samples'],
      'per_cdr_aar':{k:round(v,4) for k,v in d['per_cdr_aar'].items() if not k.endswith('_all')},'native':d['native']}
metrics={
 'task_id':'task_015_il36r_igdesign_cdr_redesign','run_id':'run_001_subagent_20261128T051639Z',
 'target':'Human IL-36R (IL1RL2/Q9HB29) D1D2; Spesolimab reference Fv from experimental 6u6u',
 'construct':{'VH':119,'VL':108,'format':'paired VH/VL Fv in Fab context','native_VL_preserved':True},
 'edit_scopes':{'HCDR3_only':{'0based_VH':[96,107],'1based_full_H':[97,108],'native':'TVVFYGEPYFPY'},
                'HCDR123':{'0based_VH':[[25,32],[50,57],[96,107]],'1based_full_H':[[26,33],[51,58],[97,108]],
                           'native':{'HCDR1':'GYSFTSSW','HCDR2':'INPGNVRT','HCDR3':'TVVFYGEPYFPY'}}},
 'numbering_basis':'PDB author/positional on the 6u6u H chain; no Kabat/IMGT scheme declared',
 'metrics_definitions':{
   'AAR':'fraction of position-aligned designed residues matching native CDR (0-1, higher); 1-shot = 1 sample; best-of-100 = max over a separate 100-sample pool; per-CDR maxima may belong to different sequences; framework/VL excluded from denominator',
   'scRMSD':'backbone N/CA/C/O RMSD in angstrom (lower) after one Kabsch fit on VH+VL framework excluding VH CDRs and VL 24-34/50-56/89-97; regions measured in that common frame without refit'},
 'native_recovery':aar,
 'structural_consistency':{
   'predictor':'ABB2 (ABodyBuilder2, ImmuneBuilder), rank-0 unrefined model',
   'env':'/home/boltzmann10/anaconda3/envs/rl_structure (Py3.10.20, torch 2.10.0+cu128)',
   'wrapper_sha256':'969ccde79e425170f91555d5b1c6e9df8b1f6d926682e0ffdcce8ff25a45d5e9',
   'amendment_sha256':sha(ROOT+'/research/amendment_E3_frozen.json'),
   'reference':'experimental 6u6u Fv VH119/VL108 (6u6u.pdb sha '+sha(ROOT+'/src/inputs/6u6u.pdb')+')',
   'atoms':['N','CA','C','O'],'units':'angstrom',
   'native_control':abb2['native_control'],
   'members':abb2['candidates'],
   'scope_label':'predictor-specific independent-method local evaluation; NOT Boltz2 and NOT a released-paper evaluation unless native gate passes'},
 'generation':{'IgDesign':{'seed':0,'budgets':[1,100],'orders_x_pmpnn_x_lm':['1x1x1','10x10x1'],'temperature':0.5,'precision':'fp16 hardware adaptation','condition_on_light':True,'condition_on_antigen':True},
   'AntiBMPNN':{'job_ids':{'HCDR3':'6b0a6b8e1505444128c173e8','HCDR123':'6b0a6b9cf6e78e99d59f7937'},'generation_count':40,'model':'antibmpnn_020','temperature':0.1,'backbone_noise':0.0,'seed':37}},
 'candidate_count':len(abb2['candidates']),
 'selection':{'IgDesign':'top-3 distinct by ascending CE loss','AntiBMPNN':'top-3 distinct by descending reported generation score (negative log-likelihood; labels identify the fixed evaluated panel, not best-likelihood winners)'},
 'candidate_hashes':{p['member_id']:{'vh_sha256':hashlib.sha256(p['vh'].encode()).hexdigest(),
     'vl_sha256':hashlib.sha256(p['vl'].encode()).hexdigest()} for p in json.load(open(RAW+'/boltz2_panel.json'))},
 'provenance':{'panel_sha256':sha(RAW+'/boltz2_panel.json'),'abb2_metrics_sha256':sha(RAW+'/abb2_scrmsd.json')},
 'external_blocker':{'Boltz2':'13 jobs accepted/unknown after >7h service-pending; no metrics downloaded; partial/blocked; not resubmitted; metrics UNAVAILABLE, not zero',
   'job_map_sha256':sha(ROOT+'/src/inputs/submitted_requests/boltz2_job_map.json')},
 'unavailable_or_not_applicable':{'experimental_binding_affinity':'not applicable (no assay in task)',
   'Boltz2_scRMSD':'unavailable (external queue pending)','paper_predictor_equivalence_for_ABB3/ABB3-LM/ESMFold':'not executed in this repair'},
 'limitations':['Computational recovery and scRMSD do not establish experimental affinity or function.',
   'Native ABB2 control reproduces published row within the pre-frozen tolerance, but this is a local reimplementation, not the released evaluator byte-for-byte.']
}
open(OUT+'/metrics.json','w').write(json.dumps(metrics,indent=2)+'\n')
print('metrics.json',sha(OUT+'/metrics.json')[:12])
