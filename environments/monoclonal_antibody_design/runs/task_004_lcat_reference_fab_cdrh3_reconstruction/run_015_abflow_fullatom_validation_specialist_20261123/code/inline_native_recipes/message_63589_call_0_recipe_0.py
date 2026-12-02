import subprocess, json, hashlib
R='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124/benchmark_recovery_20261126T050919Z'
L='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
# r-s2-fold is still 'planned' (manual stage never validated). Block it with the recorded execution result
# (fold ran but failed geometry gate), then replace with WF4-B co-design generation preserving workflow/operation/endpoints.
subprocess.run(['python3',L,'--root',R,'block','--stage','r-s2-fold','--reason','Executed CSP struct-only fold of 32 injected complexes (3 min, 32 outputs) but r-s3 identity/geometric gate shows collapsed H3 in ALL 32 (7 bonds<2.5 A each, min 0.07 A); invalid as candidate-specific structures. Negative preserved in runs/s8_fullatom_candidates/; WF4-B co-design qualified as same-objective replacement.'],capture_output=True,text=True)
plan=json.load(open(R+'/execution/plan.json'))
s2=[s for s in plan['stages'] if s['id']=='r-s2-fold'][0]
rep=dict(s2)
rep['id']='r-s2-codesign'
rep['operation']=s2['operation']  # preserve operation text
rep['tool']='AbFlow generate.py co-design (paratope_centric_design.ckpt)'
rep['version']='repo df39b478; ckpt fcc614dc; struct_only=False cdr_type=[H3]; WF4-B'
rep['inputs']=[{'path':R+'/runs/s10_codesign/input/5bv7.pdb','sha256':sha(R+'/runs/s10_codesign/input/5bv7.pdb')}]
rep['parameters']={'gpu':'RTX3090 under both shared locks, >=2GiB reserve','no_pep_file':True,'surf':'test_surf.pkl (antigen surface disclosed)',
 'distinctness':'co-design on non-native GLY-bridge complex (different conditioning from run_001 native-derived input)',
 'trigger':'r-s2-fold negative (all 32 H3 folds collapsed) recorded in runs/s8_fullatom_candidates/identity_gate.json'}
rep['depends_on']=list(s2['depends_on'])
rep['outputs']=[{'path':'runs/s10_codesign/out/summary.json'}]
json.dump(rep,open(R+'/execution/replacement_s2_codesign.json','w'),indent=1)
r=subprocess.run(['python3',L,'--root',R,'replace-stage','--stage','r-s2-fold','--file','execution/replacement_s2_codesign.json','--reason','WF4-B same-objective replacement after the CSP struct-only inject+fold produced collapsed H3 geometry in all 32 candidates (negative preserved). Co-design checkpoint fcc614dc (AbFlowModel struct_only=False, cdr_type=[H3]) on the verified leakage-free GLY-bridge complex is a different conditioning hypothesis from run_001; no native H3 used; identical operation/workflow/endpoints and dependency edge retained.'],capture_output=True,text=True)
print('replace:',r.stdout.strip() or r.stderr.strip()[-300:])
