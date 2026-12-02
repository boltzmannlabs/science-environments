import json, pathlib, hashlib, subprocess
base=pathlib.Path('/home/boltzmann10/new_agent_scienece_env/antibody_design')
run=base/'task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z'
src=base/'src/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z'
inp=src/'inputs'
def h(p): return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
FA=str(inp/'8tbq_sns101_allcdr_design.fasta'); AG=str(inp/'8tbq_vista_antigen_only.pdb')
NAT=str(inp/'native_cdr_sequences.json')
IG='/home/boltzmann10/MONOCLONAL_SUBAGENT/task_018_iggm_paired_cdr_sequence_structure_codesign/run_002_20261122T130920Z/tools/IgGM'
EP=[54,55,56,61,62,63,64,66,78,84,123,124,125,127]
seeds=[20261128,20261129,20261130,20261131,20261132]
# workflow plan
endpoints=[
 {'id':'E1_AAR','definition':{'metric':'per-CDR amino-acid recovery','regions':'IMGT H1,H2,H3,L1,L2,L3','units':'fraction','direction':'higher'},'control_id':'native_identity_control','required':True},
 {'id':'E2_RMSD','definition':{'metric':'per-CDR backbone RMSD N/CA/C/O','alignment':'Kabsch on paired H/L framework backbone, no loop refit','units':'Angstrom','direction':'lower'},'control_id':'native_identity_control','required':True},
 {'id':'E3_CONTACTS','definition':{'metric':'epitope heavy-atom contact count 4.5A + native contact retention','units':'count/fraction','direction':'higher'},'control_id':'native_identity_control','required':True},
 {'id':'E4_CLASHES','definition':{'metric':'nonbonded Ab-Ag heavy atom pairs <2.0A','units':'count','direction':'lower'},'control_id':'native_identity_control','required':True},
 {'id':'E5_GEOMETRY','definition':{'metric':'backbone bond/angle violations per CDR','units':'count','direction':'lower'},'control_id':'native_identity_control','required':True},
 {'id':'E6_ELIGIBILITY','definition':{'metric':'framework edits=0, native CDR lengths, pair identity, disulfides','units':'binary','direction':'gate'},'control_id':'native_identity_control','required':True},
]
workflows=[
 {'id':'WF_A','objective':'Plain IgGM six-CDR sequence/structure co-design; primary plain arm, five fixed seeds'},
 {'id':'WF_B','objective':'IgGM six-CDR co-design with antigen-context-only initialization control (distinct sampling hypothesis); five fixed seeds, separately reported'},
]
stages=[]
def stage(sid,wf,op,tool,ver,params,inputs,depends,outputs,req,kind='local',command=None,cwd='.',res=None,seed=None,endpoint=None):
    d={'id':sid,'workflow':wf,'operation':op,'tool':tool,'version':ver,'parameters':params,'inputs':inputs,
       'depends_on':depends,'outputs':outputs,'required_endpoints':req,'kind':kind,'cwd':cwd}
    if command is not None: d['command']=command
    if res: d['resources']=res
    if seed: d['seed']=seed
    if endpoint: d['endpoint']=endpoint
    return d
prep_inputs=[{'path':FA,'sha256':h(FA),'role':'masked_cdr_fasta'},
             {'path':AG,'sha256':h(AG),'role':'antigen_pdb'}]
# WF-A generation: one stage per seed (parallel-capable)
for i,seed in enumerate(seeds):
    sid=f'A_GEN_{i+1}'
    out=str(inp.parent/'raw'/f'wfA_seed_{seed}')
    stage_cmd=[
      'flock','-w','21600','/home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock',
      'env','-i','HOME=/home/boltzmann10','PATH=/home/boltzmann10/anaconda3/envs/iggm_06abc563/bin:/usr/bin:/bin',
      '/home/boltzmann10/anaconda3/envs/iggm_06abc563/bin/python',f'{IG}/design.py',
      '--fasta',FA,'--antigen',AG,'--output',out,'--num_samples','1','--steps','10',
      '--temperature','1','--chunk_size','32','--device','cuda:0','--seed',str(seed),
      '--epitope']+[str(x) for x in EP]
    stages.append(stage(sid,'WF_A','generate','IgGM design.py','06abc563+run002_seed_shim',
      {'steps':10,'temperature':1,'chunk_size':32,'num_samples':1,'epitope_antigen_A_index':EP,'device':'cuda:0'},
      prep_inputs,[],[{'path':out,'role':'generation_directory'}],['E1_AAR','E2_RMSD','E3_CONTACTS','E4_CLASHES','E5_GEOMETRY','E6_ELIGIBILITY'],
      command=stage_cmd,res={'cpu':4,'ram_mb':8192,'gpu':True},seed=seed))
# Shared scoring stage consumes all A generation + native
scoring_inputs=[{'path':NAT,'sha256':h(NAT),'role':'withheld_native_sequences'}]
for i,seed in enumerate(seeds):
    scoring_inputs.append({'path':str(inp.parent/'raw'/f'wfA_seed_{seed}'),'sha256':None,'from_stage':f'A_GEN_{i+1}','role':'generated_structures'})
# score stage needs from_stage outputs declared; use one path per producer
scoring_inputs=[x for x in scoring_inputs if x.get('from_stage') is None] + [
  {'path':str(inp.parent/'raw'/f'wfA_seed_{seed}'/'8tbq_sns101_allcdr_design_0.pdb'),'sha256':None,'from_stage':f'A_GEN_{i+1}','role':f'candidate_pdb_seed_{seed}'} for seed in seeds]
score_cmd=['/home/boltzmann10/anaconda3/envs/iggm_06abc563/bin/python',str(src/'code'/'evaluate_candidates.py'),
  '--native',NAT,'--outdir',str(inp.parent/'raw'/'scoring')]
stages.append(stage('A_SCORE','WF_A','evaluate','MAIN task-local evaluator','v1',
  {'alignment':'framework_Kabsch_NCACO_no_loop_fit','clash_cutoff_A':2.0,'epitope_cutoff_A':4.5,'controls':['identity','scrambled']},
  scoring_inputs,[f'A_GEN_{i+1}' for i in range(5)],
  [{'path':str(inp.parent/'raw'/'scoring'/'metrics_wfA.csv'),'role':'metrics_table'}],
  ['E1_AAR','E2_RMSD','E3_CONTACTS','E4_CLASHES','E5_GEOMETRY','E6_ELIGIBILITY'],
  command=score_cmd,res={'cpu':4,'ram_mb':4096,'gpu':False}))
plan={'workflows':workflows,'endpoints':endpoints,'stages':stages,
 'frozen_decisions':{'sampling_budget':'5 samples per method','seeds':seeds,'steps':10,'temperature':1,
  'checkpoint':'antibody_design_trunk.pth sha256 '+h(f'{IG}/checkpoints/antibody_design_trunk.pth'),
  'ranking_rule':'E6 eligible -> E3 contacts desc -> E4 clashes asc -> E5 violations asc -> sample ID',
  'controls':'identity native rescore (AAR=1,RMSD=0,Fnat=1), scrambled CDR negative, matched-input check',
  'heldout_status':'unverified','paper_values_scope':'SAb-2023H2-Ab population, not 8TBQ'}}
p=run/'plan.json'; p.write_text(json.dumps(plan,indent=2)+'\n')
print('plan stages',len(stages),'sha',hashlib.sha256(p.read_bytes()).hexdigest()[:16])
