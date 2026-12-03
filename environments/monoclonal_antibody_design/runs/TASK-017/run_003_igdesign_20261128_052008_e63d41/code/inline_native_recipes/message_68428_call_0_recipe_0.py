import json, hashlib, os, csv
from sci_tools import write_file
root='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_017_tnfrsf9_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
# Final cross-file verification
s=list(csv.DictReader(open(root+'/tnfrsf9_results/shortlist.csv')))
fa=open(root+'/tnfrsf9_results/designed_sequences.fasta').read()
m=json.load(open(root+'/tnfrsf9_results/metrics.json'))
sc={r['label']:r for r in json.load(open(root+'/raw/scrmsd.json'))}
checks={
 '21 unique shortlist ids':len(s)==21 and len({r['candidate_id'] for r in s})==21,
 '21 FASTA records':fa.count('>')==21,
 '21 candidate hashes':len(m['candidate_hashes'])==21,
 'rank1 unavailable':next(r for r in s if r['candidate_id']=='hcdr123_rank1')['scrmsd_HCDR3']=='',
 'rank2 correct fold':float(next(r for r in s if r['candidate_id']=='hcdr123_rank2')['scrmsd_HCDR3'])==sc['hcdr123_rank2']['HCDR3'],
 'rank3 correct fold':float(next(r for r in s if r['candidate_id']=='hcdr123_rank3')['scrmsd_HCDR3'])==sc['hcdr123_rank3']['HCDR3'],
 'canonical==results report':sha(root+'/tnfrsf9_results/report.md')==sha(root+'/results/tnfrsf9_results/report.md'),
 'AAR values present':m['recovery']['hcdr123']['one_shot']['total']==0.84,
}
print(json.dumps(checks,indent=2))
print('ALL PASS',all(checks.values()))
# run.json per ENVIRONMENT_SPEC
run={'task_id':'task_017_tnfrsf9_igdesign_cdr_redesign','run_id':'run_001_subagent_20261128T051639Z',
 'workflow_id':'igdesign_masked_reconstruction_two_scopes','lineage':'independent new run; older 20261112 run is prior evidence only, not included',
 'preparation':{'verified_inputs':'inputs/execution_records/verified_inputs.json','frozen_protocol':'STAGE_MANIFEST.md'},
 'stages':['PREP','GEN_HCDR3_manual','GEN_HCDR123_manual','EVAL_AAR_manual','BUNDLE_final_docs'],
 'tool_sources':{'design':'local IgDesign @70431eef0afa (fp16, RTX 3090)',
   'structural':'Boltzmann Multimer_Structure_Prediction (ColabFold alphafold2_multimer_v3)'},
 'supplied_inputs':{'Utomilumab-TNFRSF9.csv':sha(root+'/inputs/Utomilumab-TNFRSF9.csv'),
   'reference_structure_6MI2.pdb':sha(root+'/inputs/reference_structure_6MI2.pdb')},
 'parameters':{'samples_per_scope':100,'seed':0,'temperatures':[0.5,0.5],'dtype':'fp16','edit_scopes':['hcdr3_only','hcdr123']},
 'outcome':'complete: both edit scopes generated, AAR and own-protocol scRMSD computed, released values scoped separately, independent result review recorded',
 'artifacts':{'@results/tnfrsf9_results/':'canonical bundle (also at root tnfrsf9_results/)','@src/':'code, configs, inputs, logs','raw/':'native samples, AAR, scRMSD, AF2 jobs','structures/':'7 AF2 rank_001 models'}}
write_file(root+'/results/tnfrsf9_results/run.json',json.dumps(run,indent=2)+'\n')
print('run.json sha',sha(root+'/results/tnfrsf9_results/run.json'))
