import json, hashlib, subprocess
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
OUT=ROOT+'/results/il36r_results'
deliverables=['designed_sequences.fasta','shortlist.csv','metrics.json','benchmark_comparison.csv','report.md']
manifest={'task_id':'task_015_il36r_igdesign_cdr_redesign','run_id':'run_001_subagent_20261128T051639Z',
 'frozen_after_execution_before_review':True,
 'deliverables':{d:{'path':'results/il36r_results/'+d,'sha256':sha(OUT+'/'+d),'bytes':os.path.getsize(OUT+'/'+d)} for d in deliverables},
 'key_evidence':{
   'panel_sha256':sha(OUT+'/raw/boltz2_panel.json'),'abb2_scrmsd_sha256':sha(OUT+'/raw/abb2_scrmsd.json'),
   'amendment_sha256':sha(ROOT+'/research/amendment_E3_frozen.json'),
   'stage_manifest_sha256':sha(ROOT+'/research/stage_manifest_frozen.json'),
   'boltz2_job_map_sha256':sha(ROOT+'/src/inputs/submitted_requests/boltz2_job_map.json')},
 'native_control_gate':'PASS','predictor':'ABB2','external_blocker':'Boltz2 13 jobs accepted/unknown'}
import os
p=ROOT+'/research/result_manifest_frozen.json'; open(p,'w').write(json.dumps(manifest,indent=2)+'\n')
print('manifest sha',sha(p))
for d in deliverables: print(d,sha(OUT+'/'+d)[:12])
r=subprocess.run(['python3',LED,'--root',ROOT,'status'],capture_output=True,text=True)
d=json.loads(r.stdout); print('complete',d['completion']['complete']); print('reasons',d['completion']['reasons'][:15])
