import hashlib, json, shutil, os, datetime
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
PHASE=ROOT+'/alternatives_20261128T170632Z'; OUT=PHASE+'/results/il36r_results'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
frozen={}
for d in ['designed_sequences.fasta','shortlist.csv','metrics.json','benchmark_comparison.csv','report.md']:
    frozen['results/il36r_results/'+d]=sha(OUT+'/'+d)
frozen['results/il36r_results/raw/abb3_alt_scrmsd.json']=sha(OUT+'/raw/abb3_alt_scrmsd.json')
frozen['results/il36r_results/raw/abb2_alt_scrmsd.json']=sha(OUT+'/raw/abb2_alt_scrmsd.json')
print('frozen hashes:')
for k,v in frozen.items(): print(' ',k,v[:12])
os.makedirs(PHASE+'/research',exist_ok=True)
json.dump({'frozen_at':datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds'),
 'reason':'final-review assignment froze these exact bytes; preserve unchanged; v3 corrections go to NEW paths',
 'files':frozen},open(PHASE+'/research/frozen_review_inputs.json','w'),indent=2)
# verify current ledger state before archiving
import sqlite3
c=sqlite3.connect(PHASE+'/.execution/ledger.sqlite3')
print('stages',[(r[0],r[1]) for r in c.execute('select id,state from stages order by id')])
