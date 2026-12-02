import json, subprocess, sqlite3
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def run(a):
    r=subprocess.run(['python3',LED,'--root',ROOT]+a,capture_output=True,text=True); return r.returncode,(r.stdout+r.stderr).strip()
c=sqlite3.connect(ROOT+'/.execution/ledger.sqlite3')
s=json.loads(c.execute("select spec from stages where id='W2_100_R1'").fetchone()[0])
s['id']='W2_100_R2'; s['outputs']=[{'path':o['path'].replace('_R1.csv','_R2.csv')} for o in s['outputs']]
s['parameters']=dict(s['parameters']); s['parameters']['repair']='retry after genuine co-tenant OOM (PID 369083 8.2GB overlapped cooperative lock); verified idle GPU window'
p=ROOT+'/research/replace_W2_100_R2.json'; open(p,'w').write(json.dumps(s,indent=2))
print('replace:',run(['replace-stage','--stage','W2_100_R1','--file',p,'--reason','Genuine co-tenant OOM at model load (unrelated PID 369083 held 8.2GB); GPU now verified idle. Replacement preserves workflow/science with distinct versioned output path; original OOM attempt retained.']))
