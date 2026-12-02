import json, pathlib, hashlib
base=pathlib.Path('/home/boltzmann10/new_agent_scienece_env/antibody_design')
run=base/'task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z'
src=base/'src/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z'
plan=json.loads((run/'plan.json').read_text())
inp=src/'inputs'; IG='/home/boltzmann10/MONOCLONAL_SUBAGENT/task_018_iggm_paired_cdr_sequence_structure_codesign/run_002_20261122T130920Z/tools/IgGM'
EP=plan['frozen_decisions']['seeds']; seeds=plan['frozen_decisions']['seeds']
EPidx=[54,55,56,61,62,63,64,66,78,84,123,124,125,127]
FA=str(inp/'8tbq_sns101_allcdr_design.fasta'); AG=str(inp/'8tbq_vista_antigen_only.pdb')
def h(p): return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
prep_inputs=[{'path':FA,'sha256':h(FA),'role':'masked_cdr_fasta'},{'path':AG,'sha256':h(AG),'role':'antigen_pdb'}]
# WF-B: structure-initialized IgGM using native H/L backbone frames as init (predictor-name: NATIVE-8TBQ-FRAME oracle proxy; separately reported, not AF3)
# Distinct hypothesis: same model/weights but a declared structural prior from the reference FRAMEWORK ONLY (CDR coordinates removed).
initdir=str(inp/'wfB_init_frame_only')
pathlib.Path(initdir).mkdir(exist_ok=True)
plan['workflows'][1]['objective']='IgGM six-CDR co-design initialized from reference FRAMEWORK-ONLY backbone frames (CDR coordinates removed); distinct structural-prior hypothesis; separately reported track'
for i,seed in enumerate(seeds):
    sid=f'B_GEN_{i+1}'; out=str(inp.parent/'raw'/f'wfB_seed_{seed}')
    cmd=['flock','-w','21600','/home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock',
      'env','-i','HOME=/home/boltzmann10','PATH=/home/boltzmann10/anaconda3/envs/iggm_06abc563/bin:/usr/bin:/bin',
      '/home/boltzmann10/anaconda3/envs/iggm_06abc563/bin/python',f'{IG}/design.py',
      '--fasta',FA,'--antigen',AG,'--output',out,'--num_samples','1','--steps','10','--temperature','1',
      '--chunk_size','32','--device','cuda:0','--seed',str(seed),'--init_structure_dir',initdir,
      '--epitope']+[str(x) for x in EPidx]
    plan['stages'].append({'id':sid,'workflow':'WF_B','operation':'generate','tool':'IgGM design.py (structure-init amendment)',
      'version':'06abc563+run002_seed_shim+structure_init','parameters':{'steps':10,'temperature':1,'chunk_size':32,'num_samples':1,
      'epitope_antigen_A_index':EPidx,'init_structure_dir':initdir,'init_source':'8TBQ author H/L FRAMEWORK N/CA/C only, CDR atoms removed'},
      'inputs':prep_inputs+[{'path':initdir,'sha256':None,'role':'framework_only_init_dir'}],'depends_on':[],
      'outputs':[{'path':out,'role':'generation_directory'}],
      'required_endpoints':['E1_AAR','E2_RMSD','E3_CONTACTS','E4_CLASHES','E5_GEOMETRY','E6_ELIGIBILITY'],
      'kind':'local','command':cmd,'cwd':'.','resources':{'cpu':4,'ram_mb':8192,'gpu':True},'seed':seed})
# WF-B scoring
b_inputs=[{'path':str(inp/'native_cdr_sequences.json'),'sha256':h(inp/'native_cdr_sequences.json'),'role':'withheld_native_sequences'}]+[
 {'path':str(inp.parent/'raw'/f'wfB_seed_{s}'/'8tbq_sns101_allcdr_design_0.pdb'),'sha256':None,'from_stage':f'B_GEN_{i+1}','role':f'candidate_pdb_seed_{s}'} for i,s in enumerate(seeds)]
plan['stages'].append({'id':'B_SCORE','workflow':'WF_B','operation':'evaluate','tool':'MAIN task-local evaluator','version':'v1',
 'parameters':{'alignment':'framework_Kabsch_NCACO_no_loop_fit','clash_cutoff_A':2.0,'epitope_cutoff_A':4.5,'controls':['identity','scrambled']},
 'inputs':b_inputs,'depends_on':[f'B_GEN_{i+1}' for i in range(5)],
 'outputs':[{'path':str(inp.parent/'raw'/'scoring'/'metrics_wfB.csv'),'role':'metrics_table'}],
 'required_endpoints':['E1_AAR','E2_RMSD','E3_CONTACTS','E4_CLASHES','E5_GEOMETRY','E6_ELIGIBILITY'],
 'kind':'local','command':['/home/boltzmann10/anaconda3/envs/iggm_06abc563/bin/python',str(src/'code'/'evaluate_candidates.py'),'--native',str(inp/'native_cdr_sequences.json'),'--outdir',str(inp.parent/'raw'/'scoring')],
 'cwd':'.','resources':{'cpu':4,'ram_mb':4096,'gpu':False}})
plan['frozen_decisions']['wfB_init_source']='8TBQ author H/L FRAMEWORK N/CA/C only; CDR atoms removed; not an AF3 predictor, reported as a separate framework-prior track'
(run/'plan.json').write_text(json.dumps(plan,indent=2)+'\n')
print('stages now',len(plan['stages']),[s['id'] for s in plan['stages']])
