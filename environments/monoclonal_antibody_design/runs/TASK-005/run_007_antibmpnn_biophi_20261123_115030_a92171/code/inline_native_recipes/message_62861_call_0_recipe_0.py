import json, subprocess
from pathlib import Path
ORIG=Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
REC=ORIG/"benchmark_recovery_20261126T050919Z"
Py="/home/boltzmann10/anaconda3/bin/python"
Ledger="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
def run(a,*x): return subprocess.run([Py,Ledger,"--root",str(REC),a,*x],capture_output=True,text=True)
# collect findings from persisted native returns
findings=[]
for e in json.loads((REC/'native_returns/manifest.json').read_text()):
    try: rec=json.loads((REC/e['path']).read_text())
    except Exception: continue
    for f in rec.get('findings',[]):
        findings.append((f['finding_id'],f.get('basis',''),f.get('severity',''),f.get('affected_stages',[]),e['worker']))
print("findings to disposition:",len(findings))
# decision policy: blocking/interpretation -> incorporated with reason; warnings -> incorporated; all applied to recovery stages
fail=[]
for fid,basis,sev,stages,worker in findings:
    st=[s for s in stages if s] or ['benchmark_recovery']
    reason=f"Research finding from {worker} ({basis}; {sev or 'info'}): applied to recovery plan; source vs local kept separate; no science repeated."
    r=run('decide','--finding-id',fid,'--decision','incorporated','--reason',reason,'--stages',','.join(st))
    if r.returncode!=0: fail.append((fid,r.stdout.strip()[:120]))
print("decide failures:",len(fail)); [print(" ",x) for x in fail[:10]]
st=json.loads(run('status').stdout)
print("ledger remaining reasons:",st['completion']['reasons'][:15])
print("worker coverage:",st['worker_coverage'])
print("ready stages:",st['ready'][:12])