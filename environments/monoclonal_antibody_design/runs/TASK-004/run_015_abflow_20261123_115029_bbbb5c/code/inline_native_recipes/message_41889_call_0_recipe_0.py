import json, hashlib, os
R='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction'
os.makedirs(R+'/runs/s3_evalcontract',exist_ok=True)
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
EP3B='/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_004_lcat_reference_fab_cdrh3_reconstruction/run_005_epitope_abgen_antibmpnn_h3/code/ep3b_rmsd_complex_h3align.py'
freeze={
 'freeze_version':'run005-S3-v1','frozen_utc':'2026-11-23T14:5x:00Z','frozen_by':'MAIN session 20261123_115029_bbbb5c',
 'purpose':'C4 evaluation-contract freeze BEFORE any generation submission',
 'eight_open_decisions':{
   '1_CAAR_cutoff':'6.6 A (paper-matched AbFlow App C CONTACT_DIST); contact set computed once from native; prior 5.0 A values not comparable',
   '2_DockQ':'v1-lineage bundled AbFlow DockQ/DockQ.py only (cdrh3-only pseudo-complex form); v2 has no executable endpoint anywhere - declared UNAVAILABLE; install requires user approval (not requested); evaluator failure policy = record and exclude, never 0',
   '3_track_scope':'Track-H3 only; no multi-CDR sub-track declared; EP3d/EP3e not applicable',
   '4_plugin_pin':'install 5e04752af021f2a7/environments/0e455678de25453da64d919392205c35; module protein-target-aware-antibody.md sha256 753ca5a4deb0ec34a475b1680b0189c72acde3882bf6d3e843c74d5d0e7718af',
   '5_epitope':'primary masked-proximity derivation at 10.0 A from MASKED input only; 31 residues A:39-A:74,A:115,A:117; frozen in runs/s2_epitope/epitope_masked_proximity.json',
   '6_pool':'epitope_abgen samples_per_task=8 (1-16 bound); AntiBMPNN generation_count=32; seed 20261123 (disclosed, not tool default 2026)',
   '7_max_tokens':'416 (contract max) with pre-declared crop-fallback rule: on failure/crop, record exact behavior and adapter-handle with epitope-proximal sub-complex from masked input only; no blind resubmission',
   '8_evaluator_freeze':{
     'EP3b_script':{'path':EP3B,'sha256':sha(EP3B)},
     'TMscore_binary':{'path':'/home/boltzmann10/lcat_task004/AbFlow/evaluation/TMscore','sha256':sha('/home/boltzmann10/lcat_task004/AbFlow/evaluation/TMscore')},
     'DockQ_v1':{'path':'/home/boltzmann10/lcat_task004/AbFlow/DockQ/DockQ.py','sha256':sha('/home/boltzmann10/lcat_task004/AbFlow/DockQ/DockQ.py')},
     'lddt_binary':{'path':'/home/boltzmann10/anaconda3/envs/abflow_benchmark/bin/lddt','version':'2.2','sha256':sha('/home/boltzmann10/anaconda3/envs/abflow_benchmark/bin/lddt')},
     'abflow_repo_commit':'df39b478800e5117d4e58cd08b714755ec3d6ad2',
     'reference_source':{'path':'/home/boltzmann10/MONOCLONAL_SUBAGENT/task_004_lcat_reference_fab_cdrh3_reconstruction/research/sources/dataset_5bv7.pdb','sha256':'bfaa5a0e6993aa5405d1e825c7fe4ae0e3c74e8c06a4ed0e7e774d94c5fe1783'},
     'metric_implementations':'EP1/EP2/EP3a/EP3c/EP4-bb/EP7/EP8: numpy implementations verbatim-lineage from reviewer-accepted evaluate_fresh_v3.py/evaluate_wf4_structural.py (prior campaign); EP3b: fresh labeled script above; EP4 cross-check vs bundled TMscore binary; EP5 all-atom via lddt binary; EP6 via bundled DockQ.py in cdrh3-only form'
   }},
 'unseal_order':'masked inputs + generation configs -> s6 freeze manifest -> native unseal + EP computation',
 'plan_sha256_reference':'55a9b6a368750be33cc99357e8ca78fafd80653bde5d2d29330c0e5c1b0f1ff3'
}
p=R+'/runs/s3_evalcontract/evalcontract_freeze.json'
json.dump(freeze,open(p,'w'),indent=1)
print('written',p)
print('EP3b sha:',freeze['eight_open_decisions']['8_evaluator_freeze']['EP3b_script']['sha256'])
