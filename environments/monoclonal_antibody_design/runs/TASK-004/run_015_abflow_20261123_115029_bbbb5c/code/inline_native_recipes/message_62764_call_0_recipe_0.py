# Freeze endpoint definitions BEFORE any scoring/outcome inspection (prerequirement).
import json, hashlib, datetime, os
R='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124/benchmark_recovery_20261126T050919Z'
plan=json.load(open(R+'/execution/plan.json'))
freeze={'frozen_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
 'status':'PRE-OUTCOME FROZEN — no candidate metrics inspected before this record',
 'plan_sha256':hashlib.sha256(open(R+'/execution/plan.json','rb').read()).hexdigest(),
 'endpoints':plan['endpoints'],
 'decisions':{
  'lddt_radius_A':15,'lddt_mode':'all-atom (-x), distinct from prior backbone-only 0.6668',
  'DockQ_version':'v1-lineage bundled DockQ.py sha c89dd07e, cdrh3-only (bak_dockq.py form); v2 not installed -> UNAVAILABLE',
  'clash_cutoff_A':2.0,'contact_cutoff_A':6.6,
  'RMSD_variants':'EP3a/EP3b/EP3c kept separate; Table1/Table2 never merged',
  'missing_policy':'UNAVAILABLE as string, never zero; record+exclude DockQ failures',
  'comparison':'single 5BV7 case vs 60-case aggregates = context bands only; no reproduction claim',
  'no_leak':'no native H3 sequence/coordinates/pose in generation; public-reference exposure recorded honestly'},
 'source_hashes':{'cal_metrics.py':'7c4413ee','DockQ.py':'c89dd07e','lddt.py':'717ff50d','complex_structure_prediction.ckpt':'e079d3cf'}}
json.dump(freeze,open(R+'/runs/s9_eval/endpoint_definitions.json','w'),indent=1) if os.path.isdir(R+'/runs/s9_eval') else None
os.makedirs(R+'/runs/s9_eval',exist_ok=True)
json.dump(freeze,open(R+'/runs/s9_eval/endpoint_definitions.json','w'),indent=1)
print('frozen:',R+'/runs/s9_eval/endpoint_definitions.json')
print('sha:',hashlib.sha256(open(R+'/runs/s9_eval/endpoint_definitions.json','rb').read()).hexdigest()[:16])
