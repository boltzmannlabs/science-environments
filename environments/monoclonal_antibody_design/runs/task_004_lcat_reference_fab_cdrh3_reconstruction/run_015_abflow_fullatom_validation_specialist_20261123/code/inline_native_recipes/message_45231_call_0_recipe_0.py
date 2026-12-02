import json, os
NEW='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124'
os.makedirs(NEW+'/execution',exist_ok=True)
def ep(i,metric,region,protocol,control):
    return {'id':i,'required':True,'definition':{'metric':metric,'region':region,'protocol':protocol},'control_id':control}
NAT='native_5bv7_reference'
SRC='/home/boltzmann10/MONOCLONAL_SUBAGENT/task_004_lcat_reference_fab_cdrh3_reconstruction/research/sources/dataset_5bv7.pdb'
SRC_SHA='bfaa5a0e6993aa5405d1e825c7fe4ae0e3c74e8c06a4ed0e7e774d94c5fe1783'
endpoints=[
 ep('EP1_AAR_H3','AAR over the 19 masked CDR-H3 positions','chain C IMGT 105-117 incl. icodes; position-wise; no cyclic matching','identity count / 19; native read only after unseal',NAT),
 ep('EP2_CAAR_H3','CAAR: AAR restricted to native H3 contact positions','native-frame contact set <6.6 A to antigen (CONTACT_DIST)','contact set computed once from native; held constant per lane',NAT),
 ep('EP3a_RMSD_fv_inplace','whole-Fv in-place CA RMSD','chains C+B, antigen excluded, complex frame','no superposition; released-evaluator variant',NAT),
 ep('EP3b_RMSD_complex_H3align','RMSD complex @H3-align','entire complex C+B+A CA','Kabsch on H3 CA then complex-wide RMSD; fresh labeled script; Sec 5.2 variant',NAT),
 ep('EP3c_RMSD_h3_inplace','in-place CDR-H3 CA RMSD','19-res H3 only','no Kabsch; absolute frame; App C variant',NAT),
 ep('EP4_TMscore_fv','TM-score over antibody Fv','CA, C+B merged single chain','optimal superposition, 0-1 normalized',NAT),
 ep('EP5_lDDT_fv','lDDT agreement-to-reference','antibody Fv merged; superposition-free; NOT pLDDT','all-atom lddt 2.2 binary where sidechains present; bb implementation labeled',NAT),
 ep('EP6_DockQ_v1_h3only','DockQ v1 cdrh3-only pseudo-complex vs antigen','antigen A vs H3-only pseudo-chain','bundled DockQ.py c89dd07e; failures recorded+excluded never 0; v2 UNAVAILABLE',NAT),
 ep('EP7_interface_contacts_clashes','interface contacts and clashes H3 vs antigen','H3 vs antigen A heavy atoms','contacts <6.6 A, clashes <2.0 A, denominators recorded',NAT),
 ep('EP8_constraint_compliance','constraint compliance','candidate vs masked input','out-of-mask edits (all non-H3 CDR edits recorded as declared deviations, dual-record); window spacing <=4.2 A; pairing; L4F/N5D preserved','masked_input_s0'),
 ep('EP9_evidence_integrity','evidence integrity','freeze manifest + exposure ledger','freeze before unseal; identity_to_native flagged; per-candidate separate from aggregates; exposure ledger','freeze_manifest'),
]
# reuse verified upstream artifacts as absolute inputs
S0_PDB='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/runs/s0_masked_input/masked_5bv7_cdrh3_masked.pdb'
S0_GATE='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/runs/s0_masked_input/s0_gate.json'
S1_AB='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/runs/s1_adapter/antibody_HL_masked.pdb'
S1_AG='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/runs/s1_adapter/antigen_A.pdb'
S3_FRZ='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/runs/s3_evalcontract/evalcontract_freeze.json'
def sha(p):
    import hashlib; return hashlib.sha256(open(p,'rb').read()).hexdigest()
stages=[
 {'id':'s0-reuse-gate','workflow':'wf-b-run006','operation':'reuse verified masked-input artifacts with fresh hash verification',
  'tool':'MAIN_preprocess','version':'run006-S0-reuse',
  'inputs':[{'path':SRC,'sha256':SRC_SHA}],
  'parameters':{'reused_outputs':[{'path':S0_PDB,'sha256':sha(S0_PDB)},{'path':S0_GATE,'sha256':sha(S0_GATE)},{'path':S1_AB,'sha256':sha(S1_AB)},{'path':S1_AG,'sha256':sha(S1_AG)}],
   'note':'deterministic rebuild verified 2026-11-23 (gate all-pass); reuse permitted by reviewer/input-identity findings'},
  'seed':None,'depends_on':[],
  'outputs':[{'path':'runs/s0_reuse/reuse_manifest.json'}],'required_endpoints':[],'kind':'manual'},
 {'id':'s2-agcdr-submit','workflow':'wf-b-run006','operation':'agcdr_diff bounded pilot on masked split (single submission, poll same doc_id)',
  'tool':'boltzmann_submit(agcdr_diff)','version':'plugin pin 5e04752af021f2a7/env 0e455678de25453da64d919392205c35; contracts 06987e8c',
  'inputs':[{'from_stage':'s0-reuse-gate','path':'runs/s0_reuse/reuse_manifest.json'}],
  'parameters':{'job_name':'agcdr_diff','experiment_data':{'antibody_pdb_path':'<uploaded 1a1b79dd file>','antigen_pdb_path':'<uploaded d532ebca file>','num_samples':8,'num_steps':50},
   'pilot_semantics':'exactly one submission; rejection = recorded negative; inspect numbering/passthrough/error before any scaling; gap acceptance contractually undocumented (pilot hypothesis)',
   'no_seed_field':'agcdr_diff exposes no seed; determinism unknown, disclosed'},
  'seed':None,'depends_on':['s0-reuse-gate'],
  'outputs':[{'path':'runs/s2_agcdr/out/'}],'required_endpoints':[],'kind':'remote'},
 {'id':'s3-realize','workflow':'wf-b-run006','operation':'sequence realization on designed backbones (AntiBMPNN remote, H3 window per backbone) + renumber adapter',
  'tool':'boltzmann_submit(AntiBMPNN)','version':'plugin pin as s2',
  'inputs':[{'from_stage':'s2-agcdr-submit','path':'runs/s2_agcdr/out/'}],
  'parameters':{'job_name':'AntiBMPNN','experiment_data':{'chains_to_design':['C'],'generation_count':32,'residue_positions_to_design':'{C: per-backbone one-based H3 window from renumber adapter}'},'seed_disclosure':20261123,
   'note':'agcdr_diff may emit backbone-only outputs; if full sequences present, realization may be satisfied by the generator itself (recorded)'},
  'seed':20261123,'depends_on':['s2-agcdr-submit'],
  'outputs':[{'path':'runs/s3_realize/out/'}],'required_endpoints':[],'kind':'remote'},
 {'id':'s4-freeze','workflow':'wf-b-run006','operation':'candidate freeze before native unseal (hashes+timestamp+ranking basis)',
  'tool':'MAIN_governance','version':'run006-S4',
  'inputs':[{'from_stage':'s3-realize','path':'runs/s3_realize/out/'}],
  'parameters':{'ranking_basis':'deterministic order from generation (agcdr_diff sample index, AntiBMPNN confidence where available); declared pre-freeze','identity_to_native':'flagged not passed'},
  'seed':None,'depends_on':['s3-realize'],
  'outputs':[{'path':'runs/s4_freeze/freeze_manifest.json'}],'required_endpoints':[],'kind':'manual'},
 {'id':'s5-evaluate','workflow':'wf-b-run006','operation':'unseal native + EP1-EP9 evaluation with frozen definitions',
  'tool':'MAIN_evaluator (evaluate_run005.py reused; EP3b script; bundled DockQ/TMscore/lddt)','version':'run006-eval (contract run005-S3-v1 UNCHANGED)',
  'inputs':[{'from_stage':'s4-freeze','path':'runs/s4_freeze/freeze_manifest.json'},{'path':SRC,'sha256':SRC_SHA}],
  'parameters':{'contact_cutoff_A':6.6,'clash_cutoff_A':2.0,'dockq_failure_policy':'record+exclude','EP8_dual_record':'every non-H3 CDR edit recorded as declared deviation (all-CDR generator)'},
  'seed':None,'depends_on':['s4-freeze'],
  'outputs':[{'path':'runs/s5_eval/metrics_per_candidate.json'},{'path':'runs/s5_eval/metrics_summary.json'}],
  'required_endpoints':[e['id'] for e in endpoints],'kind':'manual'},
 {'id':'s7-csp-assess','workflow':'wf-c-run007','operation':'WF-C route a: independent CSP/ddG assessment of run_006 frozen pool (struct_generate.py local under GPU lock)',
  'tool':'AbFlow complex_structure_prediction.ckpt e079d3cf + evaluation/pred_ddg.py','version':'repo df39b478; env abflow_benchmark',
  'inputs':[{'from_stage':'s4-freeze','path':'runs/s4_freeze/freeze_manifest.json'},{'path':'/home/boltzmann10/lcat_task004/AbFlow/checkpoints/complex_structure_prediction.ckpt','sha256':'e079d3cf0a6222eb9e7eb3e7cc396b8eb2916c7cf7f0a76988dbef61a448c2fb'}],
  'parameters':{'route':'a (assessment of frozen pool; declared dependency with pool sha+timestamp)','pep_cache_inspection':'REQUIRED pre-run: inspect checkpoint flags + cached 5bv7 X/S provenance in test.pkl; reference-containing cache only for labeled post-freeze control/evaluation use; never for candidate reconstruction (user condition 2026-11-24)',
   'gpu_lock':'/home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock (bounded stage)','smoke_test':'bounded CSP smoke test before scaling','ddg':'auxiliary pred_ddg column, kept separate from EP endpoints',
   'route_b_fallback':'single-fold generator lane only if run_006 terminally fails (recorded)'},
  'seed':None,'depends_on':['s4-freeze'],
  'outputs':[{'path':'runs/s7_csp/csp_assessment.json'}],'required_endpoints':[],'kind':'manual'},
 {'id':'s6-package','workflow':'wf-b-run006','operation':'task-spec deliverables in lcat_results/ + environment configs/src/results run_006/run_007 packaging',
  'tool':'MAIN_packaging','version':'run006-S6',
  'inputs':[{'from_stage':'s5-evaluate','path':'runs/s5_eval/metrics_summary.json'},{'from_stage':'s7-csp-assess','path':'runs/s7_csp/csp_assessment.json'}],
  'parameters':{'deliverables':['designed_sequences.fasta','metrics.json','shortlist.csv','benchmark_comparison.csv','report.md'],
   'layout':'configs/src/results run_006_agcdr_diff_gap_input_h3 + run_007_abflow_csp_ddg_selection_h3; lcat_results/ under new root; comparison.md updated','fab1_correction':'carried in report'},
  'seed':None,'depends_on':['s5-evaluate','s7-csp-assess'],
  'outputs':[{'path':'lcat_results/designed_sequences.fasta'},{'path':'lcat_results/metrics.json'},{'path':'lcat_results/shortlist.csv'},{'path':'lcat_results/benchmark_comparison.csv'},{'path':'lcat_results/report.md'}],
  'required_endpoints':[],'kind':'manual'},
]
plan={'workflows':[
   {'id':'wf-b-run006','objective':'run_006_agcdr_diff_gap_input_h3: AgCDR-Diff on the H3-gapped masked split (all-CDR sampling forced; H3-window scoring; EP8 records non-H3 edits), AntiBMPNN realization where needed, freeze before unseal, EP1-EP9 evaluation, deliverables.'},
   {'id':'wf-c-run007','objective':'run_007_abflow_csp_ddg_selection_h3: independent fold-agreement assessment (AbFlow CSP ckpt e079d3cf + ddG auxiliary) of the run_006 frozen pool; declared dependency; leakage-safe pep-cache inspection gate.'}],
  'endpoints':endpoints,'stages':stages}
json.dump(plan,open(NEW+'/execution/plan.json','w'),indent=1)
print('plan written:',len(stages),'stages')
