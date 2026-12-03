import json, hashlib
from sci_tools import write_file, terminal
RUN='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_016_tslp_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
TF='/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/tasks/monoclonal_antibody_design/task_016_tslp_igdesign_cdr_redesign.md'
BF='/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/benchmark/monoclonal_antibody_design/task_016_tslp_igdesign_cdr_redesign/reference.md'
man=f'{RUN}/inputs/execution_records/stage_manifest.json'

EP={
 'validity':{'required':True,'definition':{'metric':'V-01: every VH change inside declared mask; scope fixed before generation; protected framework, entire VL and antigen unchanged; VH/VL pairing preserved','region':'VH zero-based 25-32/50-57/96-110; full VH122+VL108','protocol':'byte-compare generated CDR strings vs native at declared positions; reject out-of-mask edits; record scope label per candidate'},'control_id':'unmodified_reference_native'},
 'aar':{'required':True,'definition':{'metric':'A-01: per-CDR amino-acid recovery on declared masked native reconstruction; 1-shot and best-of-100 reported separately; fraction 0..1 higher better','region':'HCDR1/HCDR2/HCDR3 at zero-based 25-32/50-57/96-110','protocol':'native editable sequence retained in evaluator; 100 samples per scope (10x10x1); 1-shot=lowest-CE sample; best-of-100=per-CDR max; sampling count recorded'},'control_id':'native_cdrs_in_evaluator'},
 'scrmsd':{'required':True,'definition':{'metric':'S-01: predictor-matched HCDR1/HCDR2/HCDR3/HCDR123/Fv scRMSD in Angstrom, lower better','region':'Fv CA 230 atoms (VH122+VL108); regions HCDR1 [25,33) HCDR2 [50,58) HCDR3 [96,111) union HCDR123; whole Fv','protocol':'Kabsch C-alpha alignment over all Fv atoms vs 5J13 crystal Fv; identical prep/atoms/region for native control and candidates; predictors ABB2/ABB3/ABB3-LM/ESMFold; drop missing framework residues'},'control_id':'unmodified_reference_same_protocol'},
 'shortlist':{'required':True,'definition':{'metric':'R-01: ranked nonduplicate shortlist with CDR-position diffs, geometry and sequence diversity, constraint preservation and exclusion reasons','region':'top-5 per scope by total independent CE after CDR-string dedup plus native control (separate)','protocol':'rank by mean HCDR123 scRMSD across four predictors ascending; CE, AAR and diversity reported separately; discordant predictors preserved'},'control_id':'unmodified_reference_separate'},
 'benchcmp':{'required':True,'definition':{'metric':'B-01: published computational reference values vs executed results with respective scopes and comparability labels','region':'4 predictors x 5 regions (20 released values) from positive-control CSV row; AAR no released value','protocol':'positive-control scRMSD values labelled source-reported/context only; new values labelled computed; WF-B self-reference labelled non-comparable to released; no cross-predictor superiority claims'},'control_id':'positive_control_csv_row'},
}

def stage(id,wf,op,tool,ver,inputs,params,seed,deps,outputs,eps,kind='manual',**extra):
    s={'id':id,'workflow':wf,'operation':op,'tool':tool,'version':ver,'inputs':inputs,'parameters':params,'seed':seed,'depends_on':deps,'outputs':outputs,'required_endpoints':eps,'kind':kind}
    s.update(extra); return s

def inp(path,sha256=None,from_stage=None,role=None):
    d={'path':path}
    if sha256: d['sha256']=sha256
    if from_stage: d['from_stage']=from_stage
    if role: d['role']=role
    return d

stages=[]
# S0: identity/mask/input freeze (manual)
stages.append(stage('S0_identity_freeze','wfA_crystal_reference','Freeze identity, chain map, CDR mask, input hashes and settings manifest','local python (stdlib)','stage_manifest sha256 '+sha(man),
 [inp(TF,sha(TF)),inp(BF,sha(BF)),inp(f'{RUN}/inputs/5J13.cif',sha(f'{RUN}/inputs/5J13.cif')),inp(f'{RUN}/inputs/5J13.pdb',sha(f'{RUN}/inputs/5J13.pdb')),inp(f'{RUN}/inputs/Tezepelumab-TSLP.csv',sha(f'{RUN}/inputs/Tezepelumab-TSLP.csv')),inp(f'{RUN}/inputs/native_cdrs.json',sha(f'{RUN}/inputs/native_cdrs.json'))],
 {'decisions':'see stage_manifest.json','loop_lengths':[8,8,15],'chain_map':{'C':'VH','B':'VL','A':'antigen'},'verified_VH_indices':{'GFTFRTYG':25,'IWYDGSNK':50,'ARAPQWELVHEAFDI':96}},
 None,[],['inputs/identity_verification.json','inputs/execution_records/stage_manifest.json'],[],'manual'))
# S1: generation both scopes (local GPU) - depends S0
ig_inputs=[inp('inputs/execution_records/stage_manifest.json',from_stage='S0_identity_freeze'),inp('inputs/5J13.pdb',from_stage='S0_identity_freeze')]
gen_params={'tool':'IgDesign @70431eef LMDesign+IgMPNN ACVR2B ckpts','budget':'10x10x1=100 samples/scope','temperatures':[0.5,0.5],'independent_loss':True,'condition_on_light_chain':True,'condition_on_antigen':True,'predict_light_chain':False,'epitope':'all','memory_safe':'fp16 patch recipe run_igdesign_mmap.py','scopes':['HCDR3','HCDR123']}
stages.append(stage('S1_generate_hcdr3','wfA_crystal_reference','IgDesign masked native reconstruction HCDR3-only scope','local igdesign predict.py','igdesign @70431eef; conda igdesign torch 2.15',
 ig_inputs,gen_params,0,['S0_identity_freeze'],['raw/hcdr3_samples.csv','raw/hcdr3_aar.json'],['aar'],'local',
 command=['/home/boltzmann10/anaconda3/envs/igdesign/bin/python','/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/scientific_validation/run_stage_driver.py','--stage','S1_generate_hcdr3'],cwd='.',resources={'cpu':4,'ram_mb':6000,'gpu':True,'gpu_mb':20000}))
stages.append(stage('S1_generate_hcdr123','wfA_crystal_reference','IgDesign masked native reconstruction HCDR123 scope','local igdesign predict.py','igdesign @70431eef; conda igdesign torch 2.15',
 ig_inputs,gen_params,0,['S0_identity_freeze'],['raw/hcdr123_samples.csv','raw/hcdr123_aar.json'],['aar'],'local',
 command=['/home/boltzmann10/anaconda3/envs/igdesign/bin/python','/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/scientific_validation/run_stage_driver.py','--stage','S1_generate_hcdr123'],cwd='.',resources={'cpu':4,'ram_mb':6000,'gpu':True,'gpu_mb':20000}))
# S2: validity + shortlist + CE (CPU) depends both generation
stages.append(stage('S2_validity_shortlist','wfA_crystal_reference','V-01 validity, total CE, dedup, AAR tables, top-5 per scope + native control','local python','stdlib/pandas',
 [inp('raw/hcdr3_samples.csv',from_stage='S1_generate_hcdr3'),inp('raw/hcdr3_aar.json',from_stage='S1_generate_hcdr3'),inp('raw/hcdr123_samples.csv',from_stage='S1_generate_hcdr123'),inp('raw/hcdr123_aar.json',from_stage='S1_generate_hcdr123')],
 {'CE':'sum ce_loss_independent_* per row','dedup':'exact CDR-string tuple per scope','top_n':5,'control':'native reference carried separately'},
 None,['S1_generate_hcdr3','S1_generate_hcdr123'],['tslp_results/candidates.csv','tslp_results/designed_sequences.fasta','tslp_results/shortlist_raw.csv','inputs/selected_fv_sequences.fasta'],['validity','aar','shortlist'],'local',
 command=['/home/boltzmann10/anaconda3/envs/igdesign/bin/python','/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/scientific_validation/run_stage_driver.py','--stage','S2_validity_shortlist'],cwd='.',resources={'cpu':4,'ram_mb':4000,'gpu':False}))
# S3: predictor structures (GPU) - four predictors, one stage
stages.append(stage('S3_predictor_structures','wfA_crystal_reference','Predict Fv of shortlist + native control with ABB2/ABB3/ABB3-LM/ESMFold','local predictors','ABB2 ImmuneBuilder rl_structure; ABB3 Zenodo11354577; ESMFold v0',
 [inp('inputs/selected_fv_sequences.fasta',from_stage='S2_validity_shortlist'),inp('inputs/5J13.pdb',from_stage='S0_identity_freeze')],
 {'predictors':['ABB2','ABB3','ABB3-LM','ESMFold'],'n_sequences':11,'abb2':'rank-0 unrefined','esmfold':'25xG linker, 3 recycles','abb3_weights':'Zenodo 11354577'},
 None,['S2_validity_shortlist'],['raw/structures_meta.json','raw/abb2_meta.json','raw/abb3_meta.json','raw/abb3lm_meta.json','raw/esmfold_plddt.json'],['scrmsd'],'local',
 command=['/home/boltzmann10/anaconda3/envs/igdesign/bin/python','/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/scientific_validation/run_stage_driver.py','--stage','S3_predictor_structures'],cwd='.',resources={'cpu':4,'ram_mb':6000,'gpu':True,'gpu_mb':22000}))
# S4: scRMSD + packaging (CPU) depends S3
stages.append(stage('S4_scrmsd_package','wfA_crystal_reference','S-01 scRMSD, benchmark comparison, metrics.json, report.md','local python','stdlib/numpy',
 [inp('raw/structures_meta.json',from_stage='S3_predictor_structures'),inp('inputs/selected_fv_sequences.fasta',from_stage='S2_validity_shortlist'),inp('tslp_results/shortlist_raw.csv',from_stage='S2_validity_shortlist')],
 {'alignment':'Kabsch 230 Fv CA','regions':['hcdr1','hcdr2','hcdr3','hcdr123','fv'],'units':'Angstrom','ranking':'mean HCDR123 scRMSD ascending'},
 None,['S3_predictor_structures'],['tslp_results/metrics.json','tslp_results/benchmark_comparison.csv','tslp_results/shortlist.csv','tslp_results/report.md','raw/scrmsd_all.json'],['scrmsd','shortlist','benchcmp'],'local',
 command=['/home/boltzmann10/anaconda3/envs/igdesign/bin/python','/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/scientific_validation/run_stage_driver.py','--stage','S4_scrmsd_package'],cwd='.',resources={'cpu':4,'ram_mb':4000,'gpu':False}))
# WF-B: self-reference diagnostic, separate stages (non-comparable). Uses S1 samples (same generation, shared).
stages.append(stage('S5_wfb_diagnostic','wfB_self_reference','S-01 self-reference diagnostic: each predictor prediction of native as its own target; labelled non-comparable','local python','stdlib/numpy',
 [inp('raw/structures_meta.json',from_stage='S3_predictor_structures'),inp('inputs/selected_fv_sequences.fasta',from_stage='S2_validity_shortlist')],
 {'reference':'per-predictor own native prediction','comparability':'non-comparable to released crystal values','purpose':'cancel systematic predictor bias; sensitivity check'},
 None,['S3_predictor_structures'],['raw/wfb_self_reference_metrics.json','tslp_results/wfb_comparison.csv'],['scrmsd'],'local',
 command=['/home/boltzmann10/anaconda3/envs/igdesign/bin/python','/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/scientific_validation/run_stage_driver.py','--stage','S5_wfb_diagnostic'],cwd='.',resources={'cpu':4,'ram_mb':4000,'gpu':False}))

plan={'workflows':[
 {'id':'wfA_crystal_reference','objective':'WF-A primary: locked 5J13 crystal-reference IgDesign masked reconstruction in two separately labelled scope arms (HCDR3-only, HCDR123), predictor-matched scRMSD vs crystal Fv, ranked shortlist.'},
 {'id':'wfB_self_reference','objective':'WF-B sensitivity diagnostic: predictor-self-reference scRMSD using identical generated candidates and frozen protocol, labelled non-comparable to released crystal values; tests bias cancellation hypothesis, not a peer accuracy claim.'},
],'frozen_decisions':freeze,'endpoints':EP,'stages':stages}
write_file(f'{RUN}/inputs/execution_records/plan.json',json.dumps(plan,indent=2))
r=terminal(f'python3 {LED} --root {RUN} import-plan --file {RUN}/inputs/execution_records/plan.json')
print(r['exit_code'],r['output'][:1500])
