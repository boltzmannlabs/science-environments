import json, os
R='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124/benchmark_recovery_20261126T050919Z'
OLD='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124'
def ep(i,m,r,p,c): return {'id':i,'required':True,'definition':{'metric':m,'region':r,'protocol':p},'control_id':c}
E=[
 ep('EP1_AAR','AAR over 19 masked H3 positions','chain C IMGT 105-117 incl icodes','position-wise, /19, no cyclic matching','native_reference'),
 ep('EP2_CAAR','CAAR over native H3 contacts','min heavy-atom dist <6.6 A to antigen','contact set from native computed once; 12 positions','native_reference'),
 ep('EP3a','whole-Fv in-place CA RMSD','C+B CA, complex frame','no superposition (released-evaluator variant)','native_reference'),
 ep('EP3b','RMSD complex @H3-align','whole complex C+B+A CA','Kabsch on H3 CA then complex RMSD (Sec5.2 variant)','native_reference'),
 ep('EP3c','H3 in-place CA RMSD','19-res H3 CA','no Kabsch (AppC variant)','native_reference'),
 ep('EP4_TM','TM-score Fv','merged C+B CA','optimal superposition 0-1 normalized','native_reference'),
 ep('EP5_allatom','lDDT all-atom','Fv all atoms, superpos-free','lddt -x binary (abflow_benchmark), radius pinned PRE-outcome; distinct from bb 0.6668','native_reference'),
 ep('EP6_DockQ','DockQ v1 cdrh3-only','antigen A vs H3 pseudo-chain','bundled DockQ.py c89dd07e, bak_dockq.py form; failures record+exclude','native_reference'),
 ep('EP7_contacts_clashes','interface contacts + clashes','H3 vs antigen A heavy atoms','contacts <6.6 A; clashes <2.0 A, denominators; explicit script','native_reference'),
 ep('EP8_constraint','constraint compliance','candidate vs masked input','out-of-window edits=0; anchors intact; 126-res VH; L4F/N5D preserved','masked_input'),
 ep('EP9_integrity','evidence integrity','freeze manifest + exposure','32 frozen seqs, hashes, reference exposure, single-case framing','freeze_manifest'),
]
plan={'workflows':[
 {'id':'WF4-A-recovery','objective':'Recover candidate-specific full-atom structures/interface evidence for the 32 FROZEN CSP H3 sequences by injecting each H3 into its own bridge complex, folding with CSP, verifying atom/residue/chain correspondence, and computing EP1-EP9 with declared definitions; preserve negatives and single-case framing.'}],
 'endpoints':E,
 'stages':[
 {'id':'r-s0-intake','workflow':'WF4-A-recovery','operation':'intake+freeze verification (hashes, 32 ids/20 unique, WITHHELD reference)','tool':'MAIN_preprocess','version':'recovery-S0-v1',
  'inputs':[{'path':OLD+'/runs/s4_freeze/freeze_manifest.json','sha256':'d69b49f91490ded49719557ce71eb1753988f19cecc40c78353a0104d61d52e9'},{'path':OLD+'/lcat_results/shortlist.csv','sha256':'4038cfb170ffb2922937bc43c1449f40a0fc2195d1c851fab75ffad980530908'}],
  'parameters':{'identity_gate':'32 candidate ids, 20 unique H3, all len 19, native_reference WITHHELD at freeze'},'seed':None,'depends_on':[],
  'outputs':[{'path':'runs/s8_fullatom_candidates/intake_verification.json'}],'required_endpoints':[],'kind':'manual'},
 {'id':'r-s1-injection','workflow':'WF4-A-recovery','operation':'author+unit-test H3 sequence injection adapter (32 per-candidate full-atom bridge complexes)','tool':'MAIN_preprocess','version':'recovery-S1-v1',
  'inputs':[{'from_stage':'r-s0-intake','path':'runs/s8_fullatom_candidates/intake_verification.json'}],
  'parameters':{'bridge':'a4dad73b','window':'chain C IMGT 105-117 tokens, 19 residues','controls':'0 HETATM; anchors C104/C118 intact; out-of-window byte identity; per-candidate h3_sha256'},
  'seed':None,'depends_on':['r-s0-intake'],
  'outputs':[{'path':'src/injected/injection_verification.json'},{'path':'src/injected/injected_test_set.jsonl'}],'required_endpoints':[],'kind':'manual'},
 {'id':'r-s2-fold','workflow':'WF4-A-recovery','operation':'CSP fold of 32 injected complexes (ONE heavy GPU stage, both locks, 2GiB reserve)','tool':'AbFlow struct_generate.py','version':'repo df39b478; ckpt e079d3cf',
  'inputs':[{'from_stage':'r-s1-injection','path':'src/injected/injected_test_set.jsonl'}],
  'parameters':{'gpu':'RTX3090, abort if free<2GiB or util>=90%','locks':'shared_gpu_stage.lock + shared_ram_stage.lock','batch':8,'pep_file':'NONE (leak gate)','surf':'released test_surf.pkl (antigen surface, disclosed)'},
  'seed':2023,'depends_on':['r-s1-injection'],
  'outputs':[{'path':'runs/s8_fullatom_candidates/summary.json'}],'required_endpoints':[],'kind':'manual'},
 {'id':'r-s3-identity','workflow':'WF4-A-recovery','operation':'atom/residue/chain identity + geometric distinctness gate (non-collapse)','tool':'MAIN_gate','version':'recovery-S3-v1',
  'inputs':[{'from_stage':'r-s2-fold','path':'runs/s8_fullatom_candidates/summary.json'}],
  'parameters':{'checks':'H=C L=B A=A; 126-res VH; H3 tokens present with sidechains; pairwise H3-CA RMSD+placeholder deviation; exclude collapsed candidates'},
  'seed':None,'depends_on':['r-s2-fold'],
  'outputs':[{'path':'runs/s8_fullatom_candidates/identity_gate.json'}],'required_endpoints':[],'kind':'manual'},
 {'id':'r-s4-endpoints','workflow':'WF4-A-recovery','operation':'compute EP1-EP9 with definitions frozen PRE-outcome','tool':'AbFlow cal_metrics + declared scripts','version':'recovery-S4-v1',
  'inputs':[{'from_stage':'r-s3-identity','path':'runs/s8_fullatom_candidates/identity_gate.json'}],
  'parameters':{'radius':'15 A (pinned before outcome)','DockQ':'v1 bundled only','clash_cutoff':'2.0 A','missing':'UNAVAILABLE never zero'},
  'seed':None,'depends_on':['r-s3-identity'],
  'outputs':[{'path':'runs/s9_eval/metrics.json'},{'path':'runs/s9_eval/endpoint_definitions.json'}],
  'required_endpoints':[e['id'] for e in E],'kind':'manual'},
 {'id':'r-s5-package','workflow':'WF4-A-recovery','operation':'recovery report + benchmark comparison + review manifest','tool':'MAIN_packaging','version':'recovery-S5-v1',
  'inputs':[{'from_stage':'r-s4-endpoints','path':'runs/s9_eval/metrics.json'}],
  'parameters':{'deliverables':'report_recovery.md, benchmark_comparison_recovery.csv, review_manifest.sha256; environment run_008'},
  'seed':None,'depends_on':['r-s4-endpoints'],
  'outputs':[{'path':'lcat_results/report_recovery.md'},{'path':'lcat_results/benchmark_comparison_recovery.csv'},{'path':'review_manifest.sha256'}],
  'required_endpoints':[],'kind':'manual'}],
 }
json.dump(plan,open(R+'/execution/plan.json','w'),indent=1)
print('plan written; endpoints',len(E),'stages',len(plan['stages']))
