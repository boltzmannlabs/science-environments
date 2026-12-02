import json, hashlib, subprocess, os
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
PHASE=ROOT+'/alternatives_20261128T170632Z'
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
V3=PHASE+'/results/il36r_results_v3'
eps=[{'id':'E1_validity','required':True,'definition':{'metric':'mask/VL/framework protection','region':'declared VH CDRs','protocol':'no outside-mask edit; native VL byte-identical'},'control_id':'native_reference'},
 {'id':'E2_recovery','required':True,'definition':{'metric':'numeric per-CDR amino-acid recovery AAR 0-1 higher; matches/denominator per edited CDR (HCDR1 8, HCDR2 8, HCDR3 12); joint length-weighted over 28 editable positions; protected framework/VL excluded; native control not a designed winner','region':'declared editable CDR positions with native held in evaluator','protocol':'DESIGN_A reused-panel descriptive; DESIGN_B one NEW 24-draw pool first-draw and best-of-24 (NOT separately executed 1-shot/best-of-100); DESIGN_C known-parent optimization'},'control_id':'native_reference'},
 {'id':'E3_consistency','required':True,'definition':{'metric':'backbone N/CA/C/O regional scRMSD angstrom lower','region':'HCDR1/2/3/HCDR123/Fv','protocol':'experimental 6U6U Fv VH119/VL108; one framework Kabsch excluding VH CDRs + VL 24-34/50-56/89-97; no regional refit; native control first'},'control_id':'native_reference'},
 {'id':'E4_selection','required':True,'definition':{'metric':'ranked distinct eligible pairs','region':'VH CDR edits; native VL; preserved framework','protocol':'prospective CE/NLL lower-better + diversity; no evaluator-native recovery oracle'},'control_id':'native_reference'}]
base=[{'path':'research/result_manifest_v3.json','sha256':sha(PHASE+'/research/result_manifest_v3.json')}]
def st(sid,wf,op,ins,params,deps,outs,eps2):
    return {'id':sid,'workflow':wf,'operation':op,'tool':'MANUAL REUSE of preserved real artifacts','version':'alternatives_v3 lineage','inputs':base+ins,'parameters':params,'seed':None,'depends_on':deps,'outputs':[{'path':o} for o in outs],'required_endpoints':eps2,'kind':'manual'}
def f(rel): return {'path':rel,'sha256':sha(PHASE+'/'+rel)}
plan={'workflows':[{'id':'REUSE_DESIGN','objective':'Authentic preserved design outputs (A/B/C) validated as manual reuse, no regeneration'},
 {'id':'REUSE_EVAL','objective':'Authentic preserved ABB2/ABB3 native-first metrics validated as manual reuse'},
 {'id':'CORRECT_E2','objective':'Numeric per-CDR AAR from preserved generator outputs'},
 {'id':'V3_PACKAGE','objective':'Corrected v3 five-file bundle with errata'}],
 'endpoints':eps,'stages':[
  st('V3_PREP','REUSE_DESIGN','verify_frozen_inputs_and_calculator',[f('research/calculator_checks.json')],{'lineage':'v3 correction','no_rerun':True},[],['research/result_manifest_v3.json'],[]),
  st('V3_DESIGNS','REUSE_DESIGN','manual_reuse_design_outputs',[f('results/il36r_results/raw/design_a_selected.json'),f('results/il36r_results/raw/design_b_samples.csv'),f('results/il36r_results/raw/design_c_variants.csv'),f('results/il36r_results/raw/alt_panel.json')],{'draws':{'A':0,'B':24,'C':0},'new_draws_total':24},['V3_PREP'],['results/il36r_results_v3/raw/alt_panel.json'],['E1_validity','E4_selection']),
  st('V3_E2','CORRECT_E2','numeric_aar_calculator',[f('results/il36r_results/raw/e2_aar_numeric.json')],{'denominators':{'hcdr1':8,'hcdr2':8,'hcdr3':12,'joint':28},'native_control_not_winner':True},['V3_PREP'],['results/il36r_results_v3/raw/e2_aar_numeric.json'],['E2_recovery']),
  st('V3_ABB2','REUSE_EVAL','manual_reuse_abb2',[f('results/il36r_results/raw/abb2_alt_scrmsd.json')],{'native_gate':'PASS','native_fv':0.4611},['V3_DESIGNS'],['results/il36r_results_v3/raw/abb2_alt_scrmsd.json'],['E3_consistency']),
  st('V3_ABB3','REUSE_EVAL','manual_reuse_abb3_corrected_label',[f('results/il36r_results/raw/abb3_alt_scrmsd.json'),f('results/il36r_results_v3/raw/abb3_alt_scrmsd_v3.json')],{'native_gate':'PASS','native_fv':0.6548,'erratum':'FRV-GATE-02 label only'},['V3_DESIGNS'],['results/il36r_results_v3/raw/abb3_alt_scrmsd_v3.json'],['E3_consistency']),
  st('V3_PACKAGE_STAGE','V3_PACKAGE','package_v3_bundle',[f('results/il36r_results_v3/metrics.json'),f('results/il36r_results_v3/report.md')],{'lineage':'original bundle bytes preserved'},['V3_E2','V3_ABB2','V3_ABB3'],['results/il36r_results_v3/designed_sequences.fasta','results/il36r_results_v3/shortlist.csv','results/il36r_results_v3/metrics.json','results/il36r_results_v3/benchmark_comparison.csv','results/il36r_results_v3/report.md'],['E4_selection'])]}
p=PHASE+'/research/plan_v3.json'; open(p,'w').write(json.dumps(plan,indent=2)+'\n')
r=subprocess.run(['python3',LED,'--root',PHASE,'import-plan','--file',p],capture_output=True,text=True)
print('import-plan',r.returncode,(r.stdout+r.stderr).strip())
