import subprocess, json
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def run(a):
    r=subprocess.run(['python3',LED,'--root',ROOT]+a,capture_output=True,text=True); return r.returncode,(r.stdout+r.stderr).strip()
for stage,job in [('W3_ANTIBMPNN','6b0a6b8e1505444128c173e8'),('W4_ANTIBMPNN','6b0a6b9cf6e78e99d59f7937')]:
    print(stage,run(['record-job','--stage',stage,'--job-id',job,'--state','accepted']))
# save receipts to disk
rec={'upload_receipt':'8d740dd14c8f4c7aa957e0e37a45de90','s3_path':'users/680f678c1b1d883c92aa706c/1795844989112/complex_hlr_6u6u.pdb',
 'W3':{'doc_id':'6b0a6b8e1505444128c173e8','experiment_name':'AntiBMPNN - 20261128-055003Z - 252c6f','mask':'97-108'},
 'W4':{'doc_id':'6b0a6b9cf6e78e99d59f7937','experiment_name':'AntiBMPNN - 20261128-055017Z - 2ff2c5','mask':'26-33,51-58,97-108'}}
open(ROOT+'/src/inputs/submitted_requests/antibmpnn_jobs.json','w').write(json.dumps(rec,indent=2))
print(run(['reconcile']))
