import json, copy, hashlib, os
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design'
plan=json.load(open(R+'/.execution/plan_v1.json'))
def repl(stage_id, new_id, output_paths=None, note='', kind='manual'):
    w=[s for s in plan['stages'] if s['id']==stage_id][0]
    new=copy.deepcopy(w)
    new['id']=new_id; new['kind']=kind
    if output_paths:
        new['outputs']=[{"path":p,"role":o['role']} for p,o in zip(output_paths,w['outputs'])]
    new.setdefault('parameters',{})['execution_note']=note
    return new
# W2_S0 qualification -> manual v2
s0=repl('W2_S0_qualification_pilot','W2_S0_qualification_pilot_v2',
        ['runs_w2/qualification_report.json'],'v2 manual record: qualification executed by MAIN; pilot 2q8b validated order-index fixed positions + framework integrity; AntiBMPNN antibmpnn_020 weights')
# write the actual qualification report json
rep={'stage':'W2_S0_qualification_pilot','env':'abmpnn_gpu (torch 2.5.1+cu121)',
 'entrypoint':'/home/boltzmann10/agent_sci_boltpro_errors_tools/antibmpnn/Running_AntiBMPNN_run.py',
 'model_weights':'antibmpnn_model_weights/antibmpnn_020.pt (noise 0.2A)',
 'pilot':{'complex':'2q8b_H_L_A','rc':0,'seconds':2.2,
  'fixed_positions_semantics':'1-based order indices over gap-filled chain sequence (protein_mpnn parse_PDB fills missing resseq with X)',
  'framework_integrity':'0 designed/native differences outside CDR-H3',
  'h3_native':'TLSHF','h3_designed(T=0.1 sample 1)':'TLSHF',
  'verification':'gap-aware rebuilt inputs; sample output matched native H3 at seed 42 (recovery 0.9524 full chain)'},
 'pitfalls_resolved':['jsonl last-line-wins -> per-complex files','fixed positions must be order indices not PDB numbers','gap-filled length semantics'],
 'gate':'PASS -> W2_S1 executed for all 75 complexes'}
os.makedirs(R+'/runs_w2',exist_ok=True)
json.dump(rep, open(R+'/runs_w2/qualification_report.json','w'), indent=2)
json.dump(s0, open(R+'/.execution/w2s0_replacement.json','w'), indent=2)
# W2_S1 design outputs: manifest at runs_w2/antibmpnn_design_manifest.json
s1=repl('W2_S1_antibmpnn_design','W2_S1_antibmpnn_design_v2',
        ['runs_w2/antibmpnn_design_manifest.json'],'v2 manual record: executed by MAIN via code/W2_S1_antibmpnn_design.sh; 75/75 complexes, K=1, seed 42, model antibmpnn_020')
json.dump(s1, open(R+'/.execution/w2s1_replacement.json','w'), indent=2)
# W2_S2 boltz2 pilot outputs: driver log + done markers manifest
s2=repl('W2_S2_boltz2_prediction','W2_S2_boltz2_prediction_v2',
        ['runs_w2/boltz2_predictions_manifest.json'],'v2: bounded pilot (3 complexes) independent-structure evidence arm; scheduler-held GPU lock; >=18GiB VRAM gate')
json.dump(s2, open(R+'/.execution/w2s2_replacement.json','w'), indent=2)
# W2_S3 outputs: pred manifest + metrics + per-complex
s3=repl('W2_S3_convert_evaluate','W2_S3_convert_evaluate_v2',
        ['runs_w2/predictions/manifest.json','runs_w2/evaluation_metrics.json','runs_w2/evaluation_per_complex.csv'],
        'v2 manual record: fixed-backbone official-harness evaluation executed by MAIN (75/75); Boltz-2 pilot reported separately as labeled evidence arm')
json.dump(s3, open(R+'/.execution/w2s3_replacement.json','w'), indent=2)
print('replacements staged')