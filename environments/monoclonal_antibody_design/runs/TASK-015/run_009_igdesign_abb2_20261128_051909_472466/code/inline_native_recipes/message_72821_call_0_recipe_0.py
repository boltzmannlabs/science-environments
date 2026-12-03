import json, hashlib, subprocess, os
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
PHASE=ROOT+'/alternatives_20261128T170632Z'
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
def st(sid,wf,op,tool,ver,ins,params,deps,outs,eps,kind='manual',**kw):
    d={'id':sid,'workflow':wf,'operation':op,'tool':tool,'version':ver,'inputs':ins,'parameters':params,'seed':kw.pop('seed',None),'depends_on':deps,'outputs':outs,'required_endpoints':eps,'kind':kind}
    d.update(kw); return d
fz=sha(PHASE+'/configs/frozen_settings.json')
calc=sha(PHASE+'/research/calculator_checks.json')
base=[{'path':'configs/frozen_settings.json','sha256':fz},{'path':'research/calculator_checks.json','sha256':calc}]
eps=[{'id':'E1_validity','required':True,'definition':{'metric':'mask/VL/framework protection','region':'declared VH CDRs','protocol':'no outside-mask edit, native VL byte-identical'},'control_id':'native_reference'},
 {'id':'E2_recovery','required':True,'definition':{'metric':'per-CDR AAR 0-1 higher','region':'declared editable CDRs with native in evaluator','protocol':'1-shot vs best-of-100 separate; native not a designed hit'},'control_id':'native_reference'},
 {'id':'E3_consistency','required':True,'definition':{'metric':'backbone N/CA/C/O regional scRMSD angstrom lower','region':'HCDR1/2/3/HCDR123/Fv','protocol':'experimental 6U6U Fv VH119/VL108; one framework Kabsch excluding VH CDRs + VL 24-34/50-56/89-97; no regional refit; native control first'},'control_id':'native_reference'},
 {'id':'E4_selection','required':True,'definition':{'metric':'ranked distinct eligible pairs','region':'VH CDR edits; native VL; preserved framework','protocol':'prospective CE/NLL lower-better + diversity; no evaluator-native recovery oracle'},'control_id':'native_reference'}]
plan={'workflows':[
 {'id':'A_RESELECT','objective':'Honest reselection from existing pools with corrected likelihood direction + diversity'},
 {'id':'B_NEWDESIGN','objective':'New IL-36R interface-conditioned IgDesign inverse folding with changed sampling hypothesis'},
 {'id':'C_CONSERVATIVE','objective':'Labelled conservative restricted-mutation optimization preserving native loop geometry'},
 {'id':'EVAL_LOCAL','objective':'Matched experimental-reference structural evaluation (ABB2 + ABB3 attempted)'}],
 'endpoints':eps,'stages':[
  st('ALT_PREP','A_RESELECT','prepare_and_verify','verified local code','phase-v1',base,{'checks':'calculator_checks PASS'},[],['configs/frozen_settings.json'],[],'manual'),
  st('DESIGN_A','A_RESELECT','reselect_pool','verified local code','phase-v1',base,{'direction':'CE/NLL ascending','diversity':'per-CDR max-min','new_draws':0},['ALT_PREP'],['results/il36r_results/raw/design_a_selected.json'],['E2','E4'],'manual'),
  st('DESIGN_B','B_NEWDESIGN','new_igdesign_inverse_fold','IgDesign local','70431eef',base,{'seed':101,'orders':4,'pmpnn':6,'lm':1,'temperature':0.8,'epitope':'IL-36R interface','region':'hcdr3'},['ALT_PREP'],['results/il36r_results/raw/design_b_samples.csv'],['E1','E2'],'manual'),
  st('DESIGN_C','C_CONSERVATIVE','restricted_mutation_optimization','verified local code','phase-v1',base,{'scope':'single-CDR minimal substitutions','label':'optimization_not_denovo'},['ALT_PREP'],['results/il36r_results/raw/design_c_variants.csv'],['E1','E4'],'manual'),
  st('PANEL_ALT','EVAL_LOCAL','build_distinct_panel','verified local code','phase-v1',base,{'ceiling':24,'native':1,'dedup':True},['DESIGN_A','DESIGN_B','DESIGN_C'],['results/il36r_results/raw/alt_panel.json'],['E4'],'manual'),
  st('EVAL_ABB2','EVAL_LOCAL','abb2_native_first','ABB2 local','rl_structure',base,{'native_first':True,'band':{'perCDR':0.5,'Fv':0.3}},['PANEL_ALT'],['results/il36r_results/raw/abb2_alt_scrmsd.json'],['E3'],'manual'),
  st('EVAL_ABB3','EVAL_LOCAL','abb3_native_first','ABB3 local','igdesign',base,{'native_first':True,'status':'qualified_or_blocked'},['PANEL_ALT'],['results/il36r_results/raw/abb3_alt_scrmsd.json'],['E3'],'manual'),
  st('PACKAGE_ALT','EVAL_LOCAL','package_new_bundle','verified local code','phase-v1',base,{'lineage':'prior bundle preserved'},['EVAL_ABB2','EVAL_ABB3'],['results/il36r_results/designed_sequences.fasta','results/il36r_results/shortlist.csv','results/il36r_results/metrics.json','results/il36r_results/benchmark_comparison.csv','results/il36r_results/report.md'],['E4'],'manual')]}
p=PHASE+'/research/plan.json'; open(p,'w').write(json.dumps(plan,indent=2)+'\n')
r=subprocess.run(['python3',LED,'--root',PHASE,'import-plan','--file',p],capture_output=True,text=True)
print('import-plan',r.returncode,(r.stdout+r.stderr).strip())
