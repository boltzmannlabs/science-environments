import json, pathlib, hashlib, subprocess
V=pathlib.Path('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z_ledger_v2')
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
r=subprocess.run(['python3',LED,'--root',str(V),'replace-stage','--stage','PACK','--file',str(V/'research/stage_PACK_V2.json'),
 '--reason','Documentation-only correction after NEWREV-02/07; canonical deliverable names retained; prior bytes archived by runtime.',
 '--archive-overwritten-output'],capture_output=True,text=True)
print('replace',r.returncode,r.stdout.strip()[:500],r.stderr.strip()[:200])
