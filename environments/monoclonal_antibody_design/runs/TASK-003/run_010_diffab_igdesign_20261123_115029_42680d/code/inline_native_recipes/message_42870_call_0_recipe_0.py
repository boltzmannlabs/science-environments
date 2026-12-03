import json, hashlib, subprocess
from pathlib import Path
root = Path('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task3_subagent/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison')
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
ev = {
 'outcome':'success',
 'summary':'Frozen inputs copied byte-identical into run_004 and re-verified by sha256sum: stage0_sequences.fasta aa5b18a9..., stage0_complex.pdb acf76ca9..., derived_sequences_and_analysis.json 7417aa1d..., prep_stage0_complex_chothia.pdb 8504bd48.... C93 wording adopted; seeds recorded (DiffAb 20261123, IgDesign 2000..2031); shared_gpu_stage.lock adopted as the single heavy-GPU lock (COND-1).',
 'artifacts':[{'path':'inputs/input_manifest.json','sha256':sha(root/'inputs/input_manifest.json')}],
 'endpoints':[]}
evp = root/'.execution/p0_evidence.json'; evp.write_text(json.dumps(ev))
L='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
r = subprocess.run(['python3',L,'--root',str(root),'validate','--stage','G1.P0_input_freeze','--evidence',str(evp)],capture_output=True,text=True)
print(r.stdout, r.stderr)
r = subprocess.run(['python3',L,'--root',str(root),'status'],capture_output=True,text=True)
d = json.loads(r.stdout)
print('P0 state:', [s for s in d['stages'] if s['id']=='G1.P0_input_freeze'][0]['state'] if d.get('stages') else d['completion']['reasons'][:4])