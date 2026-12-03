import json, os, hashlib

R='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction'
os.makedirs(R+'/execution',exist_ok=True)

def ep(i,metric,region,protocol,control):
    return {'id':i,'required':True,'definition':{'metric':metric,'region':region,'protocol':protocol},'control_id':control}

NAT='native_5bv7_reference'
endpoints=[
 ep('EP1_AAR_H3','AAR over the 19 masked CDR-H3 positions',
    'chain C IMGT 105-117 incl. insertion codes 111A-C/112A-C; position-wise IMGT correspondence; no cyclic/rotational matching',
    'Sequence identity count / 19; candidate residues from designed sequences/structures; native read only after unseal; denominator fixed at 19',NAT),
 ep('EP2_CAAR_H3','CAAR: AAR restricted to native H3 contact positions',
    'native-frame contact set: H3 residues with min heavy-atom distance < 6.6 A to any antigen residue (AbFlow App C CONTACT_DIST=6.6); strict IMGT positions',
    'Contact set computed once from the native complex, held constant per lane; prior 5.0 A/7-position values not comparable; 6.6 A paper-matched',NAT),
 ep('EP3a_RMSD_fv_inplace','whole-Fv in-place CA RMSD',
    'both antibody chains C+B (antigen excluded), deposited complex frame',
    'No superposition; in-place coordinates; released-evaluator variant (cal_metrics.py:112 form)',NAT),
 ep('EP3b_RMSD_complex_H3align','RMSD complex @H3-align',
    'entire antigen-antibody complex (C+B+A) CA atoms',
    'Kabsch fit on CDR-H3 CA (19 residues by IMGT token), apply transform to all complex CA, RMSD; fresh implementation code/ep3b_rmsd_complex_h3align.py (hash frozen in evalcontract); paper Sec 5.2 variant, labeled',NAT),
 ep('EP3c_RMSD_h3_inplace','in-place CDR-H3 CA RMSD',
    '19-residue H3 loop only, chain C',
    'No Kabsch; absolute complex-frame coordinates; paper App C variant',NAT),
 ep('EP4_TMscore_fv','TM-score over antibody Fv',
    'CA, antibody chains C+B merged into one chain (AbFlow convention), antigen excluded',
    'TM-score optimal superposition normalized by reference length; 0-1 output (Zhang-Skolnick form)',NAT),
 ep('EP5_lDDT_fv','lDDT agreement-to-reference',
    'antibody Fv, chains merged; superposition-free; NOT pLDDT',
    'All-atom lddt binary v2.2 (abflow_benchmark env, sha e693b00c...) where sidechains present; backbone implementation (15 A radius, 0.5/1/2 thresholds) labeled as bb where used',NAT),
 ep('EP6_DockQ_v1_h3only','DockQ v1-lineage on cdrh3-only pseudo-complex vs antigen',
    'antigen chain A vs CDR-H3-only pseudo-chain (cdrh3_only=True, HERN-consistent); chain mapping recorded',
    'Bundled AbFlow DockQ/DockQ.py (v1-lineage, sha c89dd07e...) in bak_dockq.py form; failures recorded as failed/excluded never 0 (cal_metrics.py:133 override documented); DockQ v2 unavailable (no executable endpoint; no install without user approval)',NAT),
 ep('EP7_interface_contacts_clashes','interface contacts and clashes between H3 and antigen',
    'H3 residues vs antigen chain A heavy atoms, native frame',
    'Contacts: heavy-atom pairs < 6.6 A with pair denominator; clashes: heavy-atom overlaps < 2.0 A with pair denominator recorded',NAT),
 ep('EP8_constraint_compliance','constraint compliance',
    'candidate vs masked input and unmasked residues',
    'Out-of-mask edit detection (sequence diff chains C,B outside IMGT 105-117 incl. icodes; framework coordinate regeneration recorded separately); window CA-CA spacing <= 4.2 A; chain pairing C+B; declared CDR boundaries; no six-CDR expansion; antigen L4F/N5D preserved','masked_input_s0'),
 ep('EP9_evidence_integrity','evidence integrity',
    'freeze manifest and exposure ledger',
    'Freeze manifest sha256+timestamp of candidate sequences/structures/ranking before native unseal; identity-to-native flagged not passed; per-candidate records separate from dataset summaries; aggregates only as labeled context rows; reference-exposure ledger','freeze_manifest'),
]

SRC='/home/boltzmann10/MONOCLONAL_SUBAGENT/task_004_lcat_reference_fab_cdrh3_reconstruction/research/sources/dataset_5bv7.pdb'
SRC_SHA='bfaa5a0e6993aa5405d1e825c7fe4ae0e3c74e8c06a4ed0e7e774d94c5fe1783'

stages=[
 {'id':'s0-masked-input','workflow':'wf-a-run005','operation':'fresh masked-input rebuild from hash-verified dataset source + gate',
  'tool':'MAIN_preprocess','version':'run005-S0-v1',
  'inputs':[{'path':SRC,'sha256':SRC_SHA}],
  'parameters':{'mask':'chain C IMGT 105-117 incl. 111A-C/112A-C (19 residues, 155 atom rows); order-preserving deletion',
   'checks':'source hash; chains A/B/C; L4F/N5D preserved (A4/A5 min dist to chain C 62.17 A); flanking C104/C118; zero post-mask H3 rows; removed-rows remerge byte-identity; chain roles heavy=C light=B antigen=[A] imgt per rabd_test.json entry 0'},
  'seed':None,'depends_on':[],
  'outputs':[{'path':'runs/s0_masked_input/masked_5bv7_cdrh3_masked.pdb'},{'path':'runs/s0_masked_input/s0_gate.json'}],
  'required_endpoints':[],'kind':'manual'},

 {'id':'s1-adapter-split','workflow':'wf-a-run005','operation':'split masked complex into antibody_HL and antigen_A (same frame) + manifest',
  'tool':'MAIN_preprocess','version':'run005-S1-v1',
  'inputs':[{'from_stage':'s0-masked-input','path':'runs/s0_masked_input/masked_5bv7_cdrh3_masked.pdb'}],
  'parameters':{'antibody_chains':['C','B'],'antigen_chains':['A'],'transform':'none'},
  'seed':None,'depends_on':['s0-masked-input'],
  'outputs':[{'path':'runs/s1_adapter/antibody_HL_masked.pdb'},{'path':'runs/s1_adapter/antigen_A.pdb'},{'path':'runs/s1_adapter/s1_manifest.json'}],
  'required_endpoints':[],'kind':'manual'},

 {'id':'s2-epitope-derivation','workflow':'wf-a-run005','operation':'non-leaking epitope derivation from masked input only',
  'tool':'MAIN_preprocess','version':'run005-S2-v1',
  'inputs':[{'from_stage':'s0-masked-input','path':'runs/s0_masked_input/masked_5bv7_cdrh3_masked.pdb'}],
  'parameters':{'cutoff_A':10.0,'basis':'antigen chain-A residues with any heavy atom within cutoff of any antibody (C+B) atom in masked input; H3 absent by construction','count':31},
  'seed':None,'depends_on':['s0-masked-input'],
  'outputs':[{'path':'runs/s2_epitope/epitope_masked_proximity.json'}],
  'required_endpoints':[],'kind':'manual'},

 {'id':'s3-evalcontract-freeze','workflow':'wf-a-run005','operation':'evaluation-contract freeze before generation (EP3b script hash, evaluator set + sha256, DockQ v1-only, CAAR 6.6, TM normalization, failure-exclusion override)',
  'tool':'MAIN_governance','version':'run005-S3-v1',
  'inputs':[
    {'path':'/home/boltzmann10/lcat_task004/AbFlow/evaluation/TMscore','sha256':'6564b46863d9f5ec85c89751d6fe5fed77fbcb5fe44a2e0e4d69a493cd07a0fc'},
    {'path':'/home/boltzmann10/lcat_task004/AbFlow/DockQ/DockQ.py','sha256':'c89dd07e9a45f5368c6758fead2a10bc742ccfb20b43e320aae3ac481950ce24'},
    {'path':'/home/boltzmann10/anaconda3/envs/abflow_benchmark/bin/lddt','sha256':'e693b00cd21aa19e5a040a2fbda35d845f0ea8ffcc38202c3695f132f1f0395d'}],
  'parameters':{'decisions':{
    'CAAR_cutoff_A':6.6,
    'DockQ':'v1-lineage bundled only; v2 unavailable (no executable endpoint); failures excluded not zeroed',
    'TM_normalization':'0-1 reference-length normalized',
    'lddt_env':'abflow_benchmark binary lddt 2.2 (all-atom where sidechains present); backbone fallback labeled',
    'EP3b_script':'src/task_004_lcat_reference_fab_cdrh3_reconstruction/run_005_epitope_abgen_antibmpnn_h3/code/ep3b_rmsd_complex_h3align.py',
    'plugin_pin':'install 5e04752af021f2a7/env 0e455678de25453da64d919392205c35; module protein-target-aware-antibody.md sha 753ca5a4deb0ec34a475b1680b0189c72acde3882bf6d3e843c74d5d0e7718af'},
   'seed':20261123,'seed_note':'generation seed decision for s4/s5 submissions (disclosed, not the tool default 2026)'},
  'seed':None,'depends_on':[],
  'outputs':[{'path':'runs/s3_evalcontract/evalcontract_freeze.json'}],
  'required_endpoints':[],'kind':'manual'},

 {'id':'s4-epitope-abgen','workflow':'wf-a-run005','operation':'epitope-conditioned CDR-H3 backbone regeneration (remote Boltzmann job epitope_abgen, PDB mode)',
  'tool':'boltzmann_submit','version':'plugin pin 5e04752af021f2a7/env 0e455678de25453da64d919392205c35; module sha 753ca5a4...',
  'inputs':[
    {'from_stage':'s1-adapter-split','path':'runs/s1_adapter/antibody_HL_masked.pdb'},
    {'from_stage':'s1-adapter-split','path':'runs/s1_adapter/antigen_A.pdb'},
    {'from_stage':'s2-epitope-derivation','path':'runs/s2_epitope/epitope_masked_proximity.json'}],
  'parameters':{'job_name':'epitope_abgen','experiment_data':{
    'mask_cdrs':'hcdr3','heavy_chain_id':'C','light_chain_id':'B','antigen_chain_ids':['A'],
    'epitope_residues':'A:39-A:74,A:115,A:117 (31 residues, non-leaking masked-proximity derivation, frozen in s2 artifact)',
    'samples_per_task':8,'seed':20261123,'max_tokens':416,
    'crop_fallback_rule':'if the job fails or returns cropped/partial complexes on the 612-residue input, record exact behavior and adapter-handle with an epitope-proximal sub-complex built from the masked input only (declared conditioning change); no blind resubmission'},
   'submission_policy':'single qualified submission; poll same doc_id to terminal; record-job immediately'},
  'seed':20261123,'depends_on':['s1-adapter-split','s2-epitope-derivation','s3-evalcontract-freeze'],
  'outputs':[{'path':'runs/s4_abgen/out/'},'placeholder-note: artifacts enumerated at download'],
  'required_endpoints':[],'kind':'remote'},

 {'id':'s4b-renumber','workflow':'wf-a-run005','operation':'renumber designed heavy chains to IMGT + derive one-based H3 windows per backbone (C-terminal-drop artifact guarded)',
  'tool':'MAIN_adapter','version':'run005-S4b-v1',
  'inputs':[{'from_stage':'s4-epitope-abgen','path':'runs/s4_abgen/out/'}],
  'parameters':{'scheme':'IMGT renumbering via local parser; anchors flanking C104/C118 (or motif anchors)','emit':'one-based selection covering exactly the reconstructed residues per backbone'},
  'seed':None,'depends_on':['s4-epitope-abgen'],
  'outputs':[{'path':'runs/s4b_renumber/windows.json'}],
  'required_endpoints':[],'kind':'manual'},

 {'id':'s5-antibmpnn-seqdesign','workflow':'wf-a-run005','operation':'AntiBMPNN sequence design on designed backbones (remote Boltzmann job AntiBMPNN)',
  'tool':'boltzmann_submit','version':'plugin pin as s4',
  'inputs':[
    {'from_stage':'s4-epitope-abgen','path':'runs/s4_abgen/out/'},
    {'from_stage':'s4b-renumber','path':'runs/s4b_renumber/windows.json'}],
  'parameters':{'job_name':'AntiBMPNN','experiment_data':{
    'chains_to_design':['C'],'generation_count':32,
    'residue_positions_to_design':'{C: per-backbone one-based H3 window from s4b}',
    'input_mode':'single PDB or ZIP of designed backbones (uploaded)'},
   'seed_note':'tool schema has no seed field; generation identity = uploaded backbones + window + count'},
  'seed':None,'depends_on':['s4-epitope-abgen','s4b-renumber'],
  'outputs':[{'path':'runs/s5_abmpnn/out/'}],
  'required_endpoints':[],'kind':'remote'},

 {'id':'s6-candidate-freeze','workflow':'wf-a-run005','operation':'candidate freeze: sequences/structures/ranking hashed+timestamped before native unseal',
  'tool':'MAIN_governance','version':'run005-S6-v1',
  'inputs':[{'from_stage':'s5-antibmpnn-seqdesign','path':'runs/s5_abmpnn/out/'}],
  'parameters':{'ranking_basis':'AntiBMPNN FASTA-header confidence, deterministic filename tiebreak (declared pre-freeze)','identity_to_native':'flagged, never passed'},
  'seed':None,'depends_on':['s5-antibmpnn-seqdesign'],
  'outputs':[{'path':'runs/s6_freeze/freeze_manifest.json'}],
  'required_endpoints':[],'kind':'manual'},

 {'id':'s7-evaluation','workflow':'wf-a-run005','operation':'unseal native + compute EP1-EP9 with frozen definitions',
  'tool':'MAIN_evaluator','version':'run005-eval-v1 (evaluate_run005.py + ep3b script + bundled DockQ/TMscore/lddt)',
  'inputs':[
    {'from_stage':'s6-candidate-freeze','path':'runs/s6_freeze/freeze_manifest.json'},
    {'path':SRC,'sha256':SRC_SHA}],
  'parameters':{'dockq_failure_policy':'record+exclude','lddt':'all-atom where sidechains present; backbone labeled','contact_cutoff_A':6.6,'clash_cutoff_A':2.0},
  'seed':None,'depends_on':['s6-candidate-freeze','s3-evalcontract-freeze'],
  'required_endpoints':[e['id'] for e in endpoints if e['id']!='EP9_evidence_integrity']+['EP9_evidence_integrity'],
  'outputs':[{'path':'runs/s7_eval/metrics_per_candidate.json'},{'path':'runs/s7_eval/metrics_summary.json'}],
  'kind':'manual'},

 {'id':'s8-packaging','workflow':'wf-a-run005','operation':'task-spec deliverables in lcat_results/ + environment results/src/configs layout',
  'tool':'MAIN_packaging','version':'run005-S8-v1',
  'inputs':[{'from_stage':'s7-evaluation','path':'runs/s7_eval/metrics_summary.json'}],
  'parameters':{'deliverables':['designed_sequences.fasta','metrics.json','shortlist.csv','benchmark_comparison.csv','report.md'],
   'layout':'configs/<task_id>/run_005_epitope_abgen_antibmpnn_h3.json; src/<task_id>/run_005.../; results/<task_id>/run_005.../; lcat_results/ under task dir','structures':'full-atom where available','raw':'native outputs retained'},
  'seed':None,'depends_on':['s7-evaluation'],
  'outputs':[
    {'path':'lcat_results/designed_sequences.fasta'},{'path':'lcat_results/metrics.json'},{'path':'lcat_results/shortlist.csv'},
    {'path':'lcat_results/benchmark_comparison.csv'},{'path':'lcat_results/report.md'}],
  'required_endpoints':[],'kind':'manual'},
]

plan={'workflows':[{'id':'wf-a-run005','objective':'run_005_epitope_abgen_antibmpnn_h3: epitope-conditioned CDR-H3 backbone regeneration (Boltzmann epitope_abgen, PDB mode, mask_cdrs=hcdr3) on the fresh masked 5BV7 input, followed by structure-conditioned sequence design on the DESIGNED backbones (Boltzmann AntiBMPNN, per-backbone H3 window), candidate freeze before native unseal, then EP1-EP9 evaluation vs native reference and task-spec deliverables.'}],
      'endpoints':endpoints,'stages':stages}

# sanity: required outputs
task_req=['lcat_results/designed_sequences.fasta','lcat_results/metrics.json','lcat_results/shortlist.csv','lcat_results/benchmark_comparison.csv','lcat_results/report.md']
s8=[s for s in stages if s['id']=='s8-packaging'][0]
assert task_req==[o['path'] for o in s8['outputs']], 's8 outputs must equal required outputs'

json.dump(plan,open(R+'/execution/plan.json','w'),indent=1)
print('plan written; stages:',len(stages),'endpoints:',len(endpoints))
# verify readback
d=json.load(open(R+'/execution/plan.json'))
assert len(d['stages'])==11, len(d['stages'])
print('readback OK; stage ids:',[s['id'] for s in d['stages']])
