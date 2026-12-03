import json, hashlib
from sci_tools import write_file
root='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_017_tnfrsf9_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()

endpoints=[
 {'id':'E01','definition':'Identity/validity: verified Utomilumab VH/VL pair, TNFRSF9 antigen and 6MI2 chain map; categorical PASS/FAIL frozen before generation.','control_id':'source_csv_6MI2','required':True},
 {'id':'E02','definition':'Sequence validity: edits confined to declared HCDR3-only or HCDR123 mask, entire VL and protected VH framework unchanged, loop lengths retained; zero violations.','control_id':'unmodified_reference','required':True},
 {'id':'E03','definition':'Native per-CDR amino-acid recovery, 1-shot: AAR = matched editable positions / editable positions, reported separately from best-of-100; native editable sequence retained in evaluator.','control_id':'native_sequence','required':True},
 {'id':'E04','definition':'Native per-CDR amino-acid recovery, best-of-100: max AAR over 100 samples, separate from 1-shot; mean/max/n/n_full_recovery.','control_id':'native_sequence','required':True},
 {'id':'E05','definition':'Structural consistency: own-protocol AF2-multimer CA scRMSD (A) over HCDR1/HCDR2/HCDR3/HCDR123/Fv in Angstrom, lower better, identical atoms/alignment/regions and reference control; labelled NON-COMPARABLE to released predictor rows.','control_id':'recomputed_reference_control','required':True},
 {'id':'E06','definition':'Candidate ranking: prospective frozen rule within each declared scope over eligible nonduplicate pairs with reference control; retrospective oracle kept separate; no affinity claim.','control_id':'recomputed_reference_control','required':True},
]
workflows=[
 {'id':'wf_hcdr3_only','objective':'Reference-conditioned HCDR3-only masked reconstruction and redesign of Utomilumab VH with paired VL and antigen preserved.'},
 {'id':'wf_hcdr123','objective':'Reference-conditioned joint HCDR123 masked reconstruction and redesign of Utomilumab VH with paired VL and antigen preserved.'},
]
plan={'schema_version':'2.0','task_id':'task_017_tnfrsf9_igdesign_cdr_redesign','workflows':workflows,'endpoints':endpoints,'stages':[]}
S=plan['stages']

S.append({
 'id':'PREP','workflow':'wf_hcdr3_only','operation':'prepare_verified_inputs_and_configs','tool':'local','version':'1.0',
 'parameters':{'scope':['hcdr3_only','hcdr123'],'chain_map':['A=VH','B=VL','C=antigen'],
   'HCDR_positions_0based':{'hcdr1':'25-32','hcdr2':'50-57','hcdr3':'96-104'},
   'seed':0,'samples_per_scope':100,'temperature':0.5,'dtype':'fp16'},
 'inputs':[
   {'path':'inputs/Utomilumab-TNFRSF9.csv','sha256':sha(root+'/inputs/Utomilumab-TNFRSF9.csv'),'role':'source_control'},
   {'path':'inputs/reference_structure_6MI2.pdb','sha256':sha(root+'/inputs/reference_structure_6MI2.pdb'),'role':'reference_structure'},
   {'path':'STAGE_MANIFEST.md','sha256':sha(root+'/STAGE_MANIFEST.md'),'role':'frozen_protocol'},
   {'path':'code/run_igdesign_mmap.py','sha256':sha(root+'/code/run_igdesign_mmap.py'),'role':'runner'}],
 'depends_on':[],
 'outputs':[{'path':'runs/hcdr3_only/configs/hcdr3_only.yaml'},{'path':'runs/hcdr123/configs/hcdr123.yaml'},
            {'path':'inputs/execution_records/verified_inputs.json'}],
 'required_endpoints':['E01'],'kind':'manual',
 'command':[],'cwd':'.','resources':{'cpu':1,'ram_mb':512,'gpu':False},
 'note':'Frozen configuration creation from verified inputs; no model execution.'})

for sid,wf,cfg,scope in [('GEN_HCDR3','wf_hcdr3_only','runs/hcdr3_only/configs/hcdr3_only.yaml','hcdr3_only'),
                          ('GEN_HCDR123','wf_hcdr123','runs/hcdr123/configs/hcdr123.yaml','hcdr123')]:
    S.append({
      'id':sid,'workflow':wf,'operation':'igdesign_masked_native_reconstruction','tool':'IgDesign@70431eef0afa','version':'70431eef0afa',
      'parameters':{'scope':[scope],'samples':100,'split':'10x10x1','random_seed':0,'temperature':0.5,
                    'dtype':'fp16','condition_on_light_chain':True,'condition_on_antigen':True,'predict_light_chain':False},
      'inputs':[{'path':cfg,'sha256':None,'from_stage':'PREP','role':'frozen_config'},
                {'path':'inputs/reference_structure_6MI2.pdb','sha256':sha(root+'/inputs/reference_structure_6MI2.pdb'),'role':'structure'}],
      'depends_on':['PREP'],
      'outputs':[{'path':f'runs/{scope}/results.csv'}],
      'required_endpoints':['E01','E02'],'kind':'local',
      'command':['/home/boltzmann10/anaconda3/envs/igdesign/bin/python',root+'/code/run_igdesign_mmap.py',root+'/'+cfg],
      'cwd':'.','resources':{'cpu':2,'ram_mb':2048,'gpu':True},
    })

S.append({
 'id':'EVAL_AAR','workflow':'wf_hcdr3_only','operation':'compute_per_cdr_aar','tool':'local_python','version':'1.0',
 'parameters':{'scopes':['hcdr3','hcdr123'],'rules':['1-shot','best-of-100'],'atoms':'n/a','units':'fraction'},
 'inputs':[{'path':'runs/hcdr3_only/results.csv','from_stage':'GEN_HCDR3','role':'samples'},
           {'path':'runs/hcdr123/results.csv','from_stage':'GEN_HCDR123','role':'samples'},
           {'path':'code/compute_aar.py','sha256':sha(root+'/code/compute_aar.py'),'role':'calculator'}],
 'depends_on':['GEN_HCDR3','GEN_HCDR123'],
 'outputs':[{'path':'raw/hcdr3_only_aar.json'},{'path':'raw/hcdr123_aar.json'}],
 'required_endpoints':['E03','E04'],'kind':'local',
 'command':['/home/boltzmann10/anaconda3/bin/python',root+'/code/compute_aar.py'],
 'cwd':'.','resources':{'cpu':1,'ram_mb':512,'gpu':False}})

S.append({
 'id':'BUNDLE','workflow':'wf_hcdr3_only','operation':'bundle_report_and_comparison','tool':'local_python','version':'1.0',
 'parameters':{'outputs':['designed_sequences.fasta','shortlist.csv','metrics.json','benchmark_comparison.csv','report.md'],
               'ranking':'prospective_independent_cross_entropy','released_values':'source_reported_context_only'},
 'inputs':[{'path':'raw/hcdr3_only_aar.json','from_stage':'EVAL_AAR','role':'aar_hcdr3'},
           {'path':'raw/hcdr123_aar.json','from_stage':'EVAL_AAR','role':'aar_hcdr123'},
           {'path':'runs/hcdr3_only/results.csv','from_stage':'GEN_HCDR3','role':'samples_hcdr3'},
           {'path':'runs/hcdr123/results.csv','from_stage':'GEN_HCDR123','role':'samples_hcdr123'}],
 'depends_on':['EVAL_AAR'],
 'outputs':[{'path':'results/tnfrsf9_results/designed_sequences.fasta'},{'path':'results/tnfrsf9_results/shortlist.csv'},
            {'path':'results/tnfrsf9_results/metrics.json'},{'path':'results/tnfrsf9_results/benchmark_comparison.csv'},
            {'path':'results/tnfrsf9_results/report.md'}],
 'required_endpoints':['E02','E05','E06'],'kind':'manual',
 'command':[],'cwd':'.','resources':{'cpu':1,'ram_mb':512,'gpu':False},
 'note':'Structural E05 track will be executed/registered as a linked amendment stage if AF2 jobs succeed; released predictor rows remain context-only.'})

p=root+'/research/plan.json'
write_file(p,json.dumps(plan,indent=2)+'\n')
print('stages:',[s['id'] for s in S])
print('sha',hashlib.sha256(open(p,'rb').read()).hexdigest())
