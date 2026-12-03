import hashlib, os
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
ds=['designed_sequences.fasta','shortlist.csv','metrics.json','benchmark_comparison.csv','report.md']
print('=== hash equality: canonical originals vs copies ===')
for d in ds:
    a=ROOT+'/results/il36r_results/'+d; b=ROOT+'/il36r_results/'+d
    print(d, sha(a)==sha(b), sha(a)[:12])
print('=== PACKAGE current state/spec ===')
import sqlite3,json
c=sqlite3.connect(ROOT+'/.execution/ledger.sqlite3')
r=c.execute("select state,spec,evidence from stages where id='PACKAGE'").fetchone()
s=json.loads(r[1]); print('state',r[0],'outputs',[o['path'] for o in s['outputs']],'evidence_present',bool(r[2]))
