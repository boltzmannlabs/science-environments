import json, pathlib, hashlib, subprocess
BASE=pathlib.Path('/home/boltzmann10/new_agent_scienece_env/antibody_design')
RUN=BASE/'task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z'
V=BASE/'task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z_ledger_v2'
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def sha(p): return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
plan=json.loads((V/'plan.json').read_text())
seeds=plan['frozen_decisions']['seeds']
newstages=[]
for wf in ['A','B']:
 for i,seed in enumerate(seeds,1):
    d=V/'raw'/f'wf{wf}_seed_{seed}'
    pdb=d/'8tbq_sns101_allcdr_design_0.pdb'; fa=d/'8tbq_sns101_allcdr_design_0.fasta'
    newstages.append({'id':f'{wf}_GEN_{i}','workflow':f'WF_{wf}','operation':'generate',
      'tool':'IgGM design.py','version':'06abc563+seed_shim+verified_existing_output',
      'parameters':{'steps':10,'temperature':1,'chunk_size':32,'num_samples':1,'seed':seed,'epitope_antigen_A_index':[54,55,56,61,62,63,64,66,78,84,123,124,125,127]},
      'inputs':[{'path':str(V/'inputs/8tbq_sns101_allcdr_design.fasta'),'sha256':sha(V/'inputs/8tbq_sns101_allcdr_design.fasta'),'role':'masked_cdr_fasta'},
                {'path':str(V/'inputs/8tbq_vista_antigen_only.pdb'),'sha256':sha(V/'inputs/8tbq_vista_antigen_only.pdb'),'role':'antigen_pdb'}],
      'depends_on':[],'outputs':[{'path':str(pdb),'role':'generated_structure'}],
      'required_endpoints':[e['id'] for e in plan['endpoints']],'kind':'manual','seed':seed})
# score stages: output canonical metrics under V results raw
for wf in ['A','B']:
    out=V/'raw'/'scoring'/f'metrics_wf{wf}.csv'
    newstages.append({'id':f'{wf}_SCORE','workflow':f'WF_{wf}','operation':'evaluate','tool':'MAIN evaluator','version':'v1',
      'parameters':{'alignment':'framework_Kabsch_NCACO_no_loop_fit','clash_cutoff_A':2.0,'epitope_cutoff_A':4.5},
      'inputs':[{'path':str(V/'inputs/native_cdr_sequences.json'),'sha256':sha(V/'inputs/native_cdr_sequences.json'),'role':'withheld_native'}],
      'depends_on':[f'{wf}_GEN_{i}' for i in range(1,6)],
      'outputs':[{'path':str(out),'role':'metrics_table'}],
      'required_endpoints':[e['id'] for e in plan['endpoints']],'kind':'manual'})
# packaging: all canonical results files as one manual stage
RES=V/'results/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z'
outs=[{'path':str(RES/f),'role':f} for f in ['run.json','report.md','candidates.csv','shortlist.csv','sequences.fasta','metrics.csv','benchmark_comparison.csv']]
newstages.append({'id':'PACK','workflow':'WF_A','operation':'package','tool':'MAIN assemble_results.py','version':'v1',
  'parameters':{'format':'antibody_design_bundle'},'inputs':[{'path':str(V/'raw/scoring/metrics_all.csv'),'sha256':sha(V/'raw/scoring/metrics_all.csv'),'role':'metrics'}],
  'depends_on':['A_SCORE','B_SCORE'],'outputs':outs,'required_endpoints':[],'kind':'manual'})
plan['stages']=newstages
(V/'plan.json').write_text(json.dumps(plan,indent=2)+'\n')
r=subprocess.run(['python3',LED,'--root',str(V),'import-plan','--file',str(V/'plan.json')],capture_output=True,text=True)
print('import-plan',r.returncode,r.stdout.strip()[:300],r.stderr.strip()[:200])
