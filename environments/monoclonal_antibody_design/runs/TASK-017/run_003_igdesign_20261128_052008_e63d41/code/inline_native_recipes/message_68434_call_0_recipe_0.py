import json, hashlib, os, csv
from sci_tools import write_file
root='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_017_tnfrsf9_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
runid='run_001_subagent_20261128T051639Z'
# Compact config
cfg={'use_subagent':True,'llm_model':'hy4-flash-free','llm_version':'2026-11-28','tokens_used':{'input_output':None,'cache_reads':None},'time_budget':{'minutes':None}}
write_file(root+'/configs/'+runid+'.json',json.dumps(cfg,indent=2)+'\n')
# Source workflow
wf='''# Workflow — task_017 / run_001_subagent_20261128T051639Z

Reference-conditioned heavy-chain CDR redesign of Utomilumab against human TNFRSF9 (4-1BB), using IgDesign LMDesign+ProteinMPNN masked native reconstruction at the exact required commit. Two edit scopes (HCDR3-only and HCDR123) were declared before generation and evaluated separately; the paired lambda VL, VH framework, loop lengths, backbone conditioning and antigen identity were preserved. Sampling: 100 samples per scope (10 decoding orders x 10 PMNN x 1 LM), seed 0, temperature 0.5, fp16 under a shared GPU lock. 1-shot = declared index-0 sample; best-of-100 = max over 100, reported separately, native sequence retained in evaluator. Structural consistency: Boltzmann Multimer_Structure_Prediction (ColabFold alphafold2_multimer_v3, 5 models, no templates, rank_001) for reference + six candidate folds; CA scRMSD for HCDR1/2/3/123/Fv after a single framework Kabsch fit with predicted-VH sequence-identity assertions. Released ABB2/ABB3/ABB3-LM/ESMFold rows are source-reported context only. Ranking: prospective dedupe by CDR triple and sort by independent cross-entropy per scope. Full protocol and corrections: STAGE_MANIFEST.md, research/.
'''
write_file(root+'/src/workflow.md',wf)
ryaml=f'''task_id: task_017_tnfrsf9_igdesign_cdr_redesign
run_id: {runid}
state: complete
lineage: new independent run (older 20261112 run is prior evidence only)
config: configs/{runid}.json
results: results/tnfrsf9_results/run.json
artifact_manifest: src/inputs/saved_artifacts.csv
ledger: .execution/ledger.sqlite3
'''
write_file(root+'/src/run.yaml',ryaml)
# artifact inventory
files=[]
for base in ['inputs','code','results/tnfrsf9_results','raw','research','tnfrsf9_results','configs']:
    for dirpath,_,names in os.walk(root+'/'+base):
        for n in names:
            p=os.path.join(dirpath,n); rel=os.path.relpath(p,root)
            if p.endswith(('.pyc',)): continue
            files.append({'path':rel,'bytes':os.path.getsize(p),'sha256':sha(p)})
with open(root+'/src/inputs/saved_artifacts.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=['path','bytes','sha256']); w.writeheader(); w.writerows(files)
print('inventory',len(files))
# full_config snapshot
fc={'task_id':'task_017_tnfrsf9_igdesign_cdr_redesign','run_id':runid,
 'inputs':{'csv_sha256':sha(root+'/inputs/Utomilumab-TNFRSF9.csv'),'pdb_sha256':sha(root+'/inputs/reference_structure_6MI2.pdb')},
 'settings':{'samples_per_scope':100,'seed':0,'temperature':0.5,'dtype':'fp16','edit_scopes':['hcdr3_only','hcdr123']},
 'predictor':'ColabFold alphafold2_multimer_v3 via Boltzmann Multimer_Structure_Prediction'}
write_file(root+'/src/inputs/execution_records/full_config.json',json.dumps(fc,indent=2)+'\n')
td={'records':{'C01':{'tool':'IgDesign','version':'70431eef0afa','parameters':{'samples':100,'seed':0,'temperature':0.5,'dtype':'fp16'}},
               'C02':{'tool':'Multimer_Structure_Prediction','version':'alphafold2_multimer_v3','parameters':{'models':5,'templates':False,'rank':'rank_001'}}}}
write_file(root+'/src/inputs/execution_records/tool_details.json',json.dumps(td,indent=2)+'\n')
with open(root+'/src/inputs/execution_records/run_files.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=['path','bytes','sha256']); w.writeheader(); w.writerows(files)
events=[{'event':'initialized','task_id':'task_017'},{'event':'research_handoff','native_id':'sa-0-7e4619c4'},
        {'event':'generation','stages':['GEN_HCDR3_manual','GEN_HCDR123_manual'],'samples':200},
        {'event':'structural_jobs','count':7},{'event':'result_review','native_id':'sa-0-2747080d'},
        {'event':'ledger_complete','check_complete':True}]
write_file(root+'/src/inputs/execution_records/observable_events.jsonl','\n'.join(json.dumps(e) for e in events)+'\n')
write_file(root+'/src/logs/agent_scientist_log.md','# Agent-Scientist log\n\nObservable activity in chronological order: research handoff (sa-0-7e4619c4); input verification and frozen manifest; IgDesign generation under shared GPU lock; AAR computation; 7 Boltzmann AF2 jobs; bundle assembly; two result reviews (sa-0-1d2a1bb8, sa-0-2747080d); corrections and ledger completion.\n')
write_file(root+'/src/logs/execution_summary.md','# Execution summary\n\nTwo IgDesign masked-reconstruction scopes, 100 samples each (seed 0, fp16). 34 distinct HCDR3-only and 90 distinct HCDR123 CDR triples. AAR 1-shot/best-of-100 reported separately. Seven AF2-multimer folds (reference + 6 candidates) with CA scRMSD under a frozen own protocol; released predictor rows retained separately as source-reported context. Final bundle: 21 unique paired VH/VL records, shortlist, metrics.json, benchmark_comparison.csv, report.md. Ledger check-complete=true; independent result review recorded.\n')
print('source package complete')
