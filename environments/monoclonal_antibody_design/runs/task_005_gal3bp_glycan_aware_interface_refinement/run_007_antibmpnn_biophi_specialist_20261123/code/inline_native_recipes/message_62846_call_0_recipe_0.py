import json, hashlib
from pathlib import Path
ORIG=Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
REC=ORIG/"benchmark_recovery_20261126T050919Z"
RUN=REC/"run_001_antibmpnn_interface_refinement"

def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
# Inputs that exist and are verifiable
prep_gate=str(RUN/'inputs/prep_gate.json'); frozen_panel=str(RUN/'inputs/frozen_panel.json')
task_file="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/tasks/monoclonal_antibody_design/task_005_gal3bp_glycan_aware_interface_refinement.md"
def inp(path,role): return {'path':path,'sha256':sha(path),'role':role}

# Stage IDs must cover all affected_stages labels used by findings
stage_labels=['PREP-GATE','tool_selection','accessibility','input_preparation','sequence_quality',
              'BM05-01','design','evaluation','stability','structure_prep','matched_local_comparison',
              'comparability_labels','BM05-02','BM05-03','BM05-04','paper_comparison',
              'benchmark_comparison','verification','benchmark_recovery','COORD-ACQ','FINAL-REVIEW','result_review']

endpoints=[
 {'id':'EP-RC-01','control_id':'CTRL-REF','definition':{'metric':'Paired-chain OASis humanness percentile','protocol':'BioPhi OASis 1.0.11, kabat/kabat, threshold 10%, per-chain native, conservative min aggregation','region':'VH and VL per arm'},'required':True},
 {'id':'EP-RC-02','control_id':'CTRL-REF','definition':{'metric':'Paired delta OASis percentile','protocol':'candidate minus CTRL-REF within same run, conservative min','region':'7-arm panel'},'required':True},
 {'id':'EP-RC-03','control_id':'CTRL-MUT1','definition':{'metric':'Paper-vs-local comparability label','protocol':'not_comparable columns; paper values source-reported only','region':'Mut1 geometry/salt bridge'},'required':True},
 {'id':'EP-RC-04','control_id':'CTRL-REF','definition':{'metric':'MD and glycan protocol comparability labels','protocol':'not_comparable_to_paper; local within-panel values preserved','region':'stability and glycan endpoints'},'required':True},
]

def stage(sid,label,operation,tool,kind='manual',deps=(),inputs=None,outputs=None,endpoints_used=()):
    return {'id':sid,'workflow':'wf-recovery-bm05','operation':operation,'tool':tool,'version':'1',
            'inputs':inputs or [inp(task_file,'authoritative_task')],'parameters':{'stage_label':label},
            'depends_on':list(deps),'outputs':outputs or [],'required_endpoints':list(endpoints_used),'kind':kind}

# Real execution stages (manual/local with declared outputs); conceptual label stages as manual verification companions
prep_out=str(RUN/'inputs/prep_gate.json')
stages=[
 stage('PREP-GATE','PREP-GATE','pin declarations a priori','MAIN-prepgate','manual',[],
       [inp(task_file,'task'),inp(prep_gate,'frozen_prepgate')],[{'path':'inputs/prep_gate.json'}],[]),
 stage('tool_selection','tool_selection','verify OASis route contract','BioPhi-OASis-1.0.11','manual',['PREP-GATE'],
       [inp(prep_gate,'prepgate')],[{'path':'results/tool_contract_verification.json'}],[]),
 stage('accessibility','accessibility','record CLI/DB readiness','BioPhi-OASis-1.0.11','manual',['tool_selection'],
       [inp(prep_gate,'prepgate')],[{'path':'results/route_accessibility.json'}],[]),
 stage('input_preparation','input_preparation','freeze 14-chain paired panel','MAIN-panel','manual',['accessibility'],
       [inp(frozen_panel,'frozen_panel')],[{'path':'inputs/frozen_panel.json'}],[]),
 stage('BM05-01','BM05-01','compute paired-chain OASis humanness','BioPhi-OASis-1.0.11','manual',['input_preparation'],
       [inp(frozen_panel,'panel'),inp(prep_gate,'prepgate')],
       [{'path':'results/oasis_humanness.xlsx'},{'path':'results/oasis_receipt.json'}],['EP-RC-01','EP-RC-02']),
 stage('sequence_quality','sequence_quality','aggregate per-chain humanness','MAIN-aggregation','manual',['BM05-01'],
       [{'path':'results/oasis_humanness.xlsx','from_stage':'BM05-01'},{'path':'results/oasis_receipt.json','from_stage':'BM05-01'}],
       [{'path':'results/humanness_panel.csv'}],['EP-RC-01','EP-RC-02']),
 stage('stability','stability','preserve MD values; relabel comparability','MAIN-preserve','manual',['input_preparation'],
       [inp(str(ORIG/'results/metrics.json'),'prior_metrics')],[{'path':'results/stability_preserved.json'}],['EP-RC-04']),
 stage('structure_prep','structure_prep','verify CTRL-MUT1 geometry evidence','MAIN-preserve','manual',['input_preparation'],
       [inp(str(ORIG/'results/structures/CTRL-MUT1_complex.pdb'),'mut1_pdb')],[{'path':'results/geometry_evidence.json'}],['EP-RC-03']),
 stage('matched_local_comparison','matched_local_comparison','preserve within-panel matched scores','MAIN-preserve','manual',['structure_prep'],
       [inp(str(ORIG/'results/metrics.json'),'prior_metrics')],[{'path':'results/matched_local_preserved.json'}],[]),
 stage('paper_comparison','paper_comparison','separate source-reported paper values','MAIN-source','manual',['structure_prep'],
       [inp("/home/boltzmann10/MONOCLONAL_SUBAGENT/benchmark_issues_4_5_10_11_20261125T124319Z/BENCHMARK_ISSUES.md",'issue_report')],
       [{'path':'results/paper_comparison.json'}],[]),
 stage('comparability_labels','comparability_labels','apply BM05-03/04 not_comparable labels','MAIN-labels','manual',['paper_comparison','stability'],
       [inp(str(ORIG/'results/metrics.json'),'prior_metrics')],[{'path':'results/comparability_labels.json'}],['EP-RC-03','EP-RC-04']),
 stage('design','design','preserve frozen candidate identities','MAIN-preserve','manual',['input_preparation'],
       [inp(str(ORIG/'results/designed_sequences.fasta'),'prior_designs')],[{'path':'results/design_identities_preserved.json'}],[]),
 stage('evaluation','evaluation','record original evaluation values preserved','MAIN-preserve','manual',['design'],
       [inp(str(ORIG/'results/metrics.json'),'prior_metrics')],[{'path':'results/evaluation_preserved.json'}],[]),
 stage('benchmark_comparison','benchmark_comparison','write versioned corrected comparison','MAIN-bundle','manual',['sequence_quality','comparability_labels','evaluation'],
       [{'path':'results/humanness_panel.csv','from_stage':'sequence_quality'},{'path':'results/comparability_labels.json','from_stage':'comparability_labels'}],
       [{'path':'results/benchmark_comparison.csv'},{'path':'results/metrics.json'},{'path':'results/shortlist.csv'}],['EP-RC-01','EP-RC-02','EP-RC-03','EP-RC-04']),
 stage('verification','verification','verify all new outputs and preserved bytes','MAIN-verify','manual',['benchmark_comparison'],
       [{'path':'results/benchmark_comparison.csv','from_stage':'benchmark_comparison'}],[{'path':'results/verification.json'}],[]),
 stage('benchmark_recovery','benchmark_recovery','assemble versioned recovery bundle','MAIN-bundle','manual',['verification'],
       [{'path':'results/verification.json','from_stage':'verification'}],[{'path':'report.md'}],[]),
 stage('COORD-ACQ','COORD-ACQ','record study-coordinate acquisition status','MAIN-record','manual',['benchmark_recovery'],
       [inp(str(ORIG/'results/structures/CTRL-MUT1_complex.pdb'),'mut1_pdb')],[{'path':'results/coordinate_acquisition.json'}],[]),
 stage('FINAL-REVIEW','FINAL-REVIEW','freeze review manifest','MAIN-freeze','manual',['COORD-ACQ'],
       [{'path':'report.md','from_stage':'benchmark_recovery'}],[{'path':'results/review_manifest.json'}],[]),
 stage('result_review','result_review','independent post-validation review','monoclonal-evidence-reviewer-v2','manual',['FINAL-REVIEW'],
       [{'path':'results/review_manifest.json','from_stage':'FINAL-REVIEW'}],[{'path':'results/result_review.json'}],[]),
]
# Check every stage id unique and all findings' affected_stages covered
ids={s['id'] for s in stages}
print("stages:",len(stages),"unique:",len(ids)==len(stages))
fl=set()
for e in json.loads((REC/'native_returns/manifest.json').read_text()):
    try: rec=json.loads((REC/e['path']).read_text())
    except Exception: continue
    for f in rec.get('findings',[]): fl.update(f.get('affected_stages',[]) or [])
print("finding stage labels not in plan:",sorted(fl-ids))
plan={'workflows':[{'id':'wf-recovery-bm05','objective':'Finish BM05 humanness on frozen 7-arm panel and correct comparability without repeating completed science'}],
      'endpoints':endpoints,'stages':stages}
pp=REC/'research/recovery_plan.json'; pp.write_text(json.dumps(plan,indent=1))
r=subprocess.run(["/home/boltzmann10/anaconda3/bin/python","/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py","--root",str(REC),"import-plan","--file",str(pp)],capture_output=True,text=True)
print("import-plan rc:",r.returncode,r.stdout.strip()[:300],r.stderr.strip()[:300])