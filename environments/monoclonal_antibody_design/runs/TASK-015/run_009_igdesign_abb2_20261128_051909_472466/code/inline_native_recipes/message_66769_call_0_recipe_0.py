import json, hashlib, os, subprocess
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()

# Stage plan: W1/W2 local IgDesign (4 runs: 2 budgets each), W3/W4 remote AntiBMPNN, W5 remote Boltz2 panel + local analysis.
inputs6=sha(ROOT+'/src/inputs/6u6u.pdb'); csv=sha(ROOT+'/src/inputs/Spesolimab-IL36R.csv')
def stage(sid,wf,op,tool,ver,ins,params,seed,deps,outs,eps,kind='local',**kw):
    d={'id':sid,'workflow':wf,'operation':op,'tool':tool,'version':ver,'inputs':ins,
       'parameters':params,'seed':seed,'depends_on':deps,'outputs':outs,'required_endpoints':eps,'kind':kind}
    d.update(kw); return d
PY='/home/boltzmann10/anaconda3/envs/igdesign/bin/python'
DRIVER='code/run_igdesign.py'
def local(sid,wf,op,cfg,seed,deps,out,eps):
    return stage(sid,wf,op,'IgDesign (AbSciBio pinned 70431eef)','torch2.15-cu132/transformers4.44.2',
      [{'path':'src/inputs/6u6u.pdb','sha256':inputs6},{'path':'src/code/'+cfg,'sha256':sha(ROOT+'/src/code/'+cfg)}],
      {'config':'src/code/'+cfg,'region':op,'fp16':True},seed,deps,[{'path':out}],eps,
      command=[PY,DRIVER,'--config','src/code/'+cfg],cwd='.',resources={'cpu':4,'ram_mb':3000,'gpu':True,'gpu_mb':18000})
plan={
 'workflows':[
  {'id':'W1','objective':'IgDesign HCDR3-only masked native reconstruction (1-shot + best-of-100)'},
  {'id':'W2','objective':'IgDesign HCDR123 masked native reconstruction (1-shot + best-of-100)'},
  {'id':'W3','objective':'AntiBMPNN HCDR3-only fixed-backbone redesign (40 samples)'},
  {'id':'W4','objective':'AntiBMPNN HCDR123 fixed-backbone redesign (40 samples)'},
  {'id':'W5','objective':'Matched Boltz2 Fv structural consistency of 13-member panel vs experimental 6U6U'}],
 'endpoints':[
  {'id':'E1_sequence_validity','required':True,'definition':{'metric':'mask edit validity','region':'declared VH CDR mask','protocol':'reject edits outside mask; verify framework/VL/antigen identity'},'control_id':'native_reference'},
  {'id':'E2_native_recovery','required':True,'definition':{'metric':'per-CDR positional AAR 0-1 higher','region':'declared editable CDR positions with native in evaluator','protocol':'1-shot (1 sample) and best-of-100 (max over separate 100-sample pool) reported separately'},'control_id':'native_reference'},
  {'id':'E3_structural_consistency','required':True,'definition':{'metric':'framework-aligned backbone scRMSD (angstrom, lower)','region':'HCDR1/HCDR2/HCDR3/HCDR123 + whole Fv','protocol':'Boltz2 Fv; N/CA/C/O; one Kabsch fit on VH+VL framework excluding VH CDRs and VL24-34/50-56/89-97; regions measured in common frame'},'control_id':'native_reference'},
  {'id':'E4_candidate_selection','required':True,'definition':{'metric':'ranked distinct eligible candidates','region':'VH CDR edits; native VL; preserved framework','protocol':'top-3 per route: IgDesign ascending CE loss; AntiBMPNN descending generation score; dedupe by designed VH'},'control_id':'native_reference'}],
 'stages':[
  # preparation (manual)
  stage('PREP','W1','prepare_inputs_and_masks','verified local code','sha256-of-code',
        [{'path':'src/inputs/6u6u.pdb','sha256':inputs6},{'path':'src/inputs/Spesolimab-IL36R.csv','sha256':csv}],
        {'masks':'HCDR3 97-108 / HCDR123 26-33,51-58,97-108 (1-based full H)','manifest':'research/stage_manifest_frozen.json'},
        None,[],['src/code/prep_complex_pdb.py','src/code/run_igdesign.py','research/stage_manifest_frozen.json'],[],'manual'),
  local('W1_1SHOT','W1','generate_hcdr3_1shot','hcdr3_1shot.yaml',0,[],'results/il36r_results/raw/hcdr3_1shot.csv',[],),
  local('W1_100','W1','generate_hcdr3_best100','hcdr3_100.yaml',0,['W1_1SHOT'],'results/il36r_results/raw/hcdr3_100.csv',['E2']),
  local('W2_1SHOT','W2','generate_hcdr123_1shot','hcdr123_1shot.yaml',0,[],'results/il36r_results/raw/hcdr123_1shot.csv',[],),
  local('W2_100','W2','generate_hcdr123_best100','hcdr123_100.yaml',0,['W2_1SHOT'],'results/il36r_results/raw/hcdr123_100.csv',['E2']),
  # remote AntiBMPNN stages (manual - MAIN submits via connector and records job ids)
  stage('W3_ANTIBMPNN','W3','generate_hcdr3_antibmpnn','AntiBMPNN platform','canonical-contract-v1',
        [{'path':'src/inputs/6u6u.pdb','sha256':inputs6},{'path':'src/code/prep_complex_pdb.py','sha256':sha(ROOT+'/src/code/prep_complex_pdb.py')}],
        {'chains_to_design':['H'],'residue_positions_to_design':{'H':'97-108'},'generation_count':40},
        None,[],['results/il36r_results/raw/antibmpnn_hcdr3_results.csv'],[],'manual'),
  stage('W4_ANTIBMPNN','W4','generate_hcdr123_antibmpnn','AntiBMPNN platform','canonical-contract-v1',
        [{'path':'src/inputs/6u6u.pdb','sha256':inputs6}],
        {'chains_to_design':['H'],'residue_positions_to_design':{'H':'26-33,51-58,97-108'},'generation_count':40},
        None,[],['results/il36r_results/raw/antibmpnn_hcdr123_results.csv'],[],'manual'),
  stage('W5_PANEL','W5','build_and_submit_fv_panel','Boltz2 platform','canonical-contract-v1',
        [],{'members':13,'composition':'reference+3x4 routes','atoms':'N/CA/C/O','alignment':'framework Kabsch'},
        None,['W1_100','W2_100','W3_ANTIBMPNN','W4_ANTIBMPNN'],['results/il36r_results/raw/boltz2_panel.json','results/il36r_results/raw/boltz2_metrics.json'],['E1','E3'],'manual'),
  stage('PACKAGE','W5','package_bundle','verified local code','sha256-of-code',[],
        {'deliverables':['designed_sequences.fasta','shortlist.csv','metrics.json','benchmark_comparison.csv','report.md']},
        None,['W5_PANEL'],['results/il36r_results/designed_sequences.fasta','results/il36r_results/shortlist.csv','results/il36r_results/metrics.json','results/il36r_results/benchmark_comparison.csv','results/il36r_results/report.md'],['E4'],'manual'),
 ]
}
p=ROOT+'/research/plan.json'; open(p,'w').write(json.dumps(plan,indent=2)+'\n')
r=subprocess.run(['python3',LED,'--root',ROOT,'import-plan','--file',p],capture_output=True,text=True)
print('import-plan rc',r.returncode,(r.stdout+r.stderr)[:1000])
