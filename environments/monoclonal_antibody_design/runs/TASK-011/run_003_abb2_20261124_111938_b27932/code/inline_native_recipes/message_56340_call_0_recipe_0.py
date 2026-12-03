import os, hashlib, json
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign'
P=R+'/results/run_001_full_stack'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
# verify key deliverables exist and are non-empty
checks={
 'report.md':os.path.getsize(P+'/report.md'),
 'candidates.csv':os.path.getsize(P+'/candidates.csv'),
 'shortlist.csv':os.path.getsize(P+'/shortlist.csv'),
 'sequences.fasta':os.path.getsize(P+'/sequences.fasta'),
 'metrics.json':os.path.getsize(P+'/metrics.json'),
 'benchmark_comparison.csv':os.path.getsize(P+'/benchmark_comparison.csv'),
 'SCOPE_ERRATUM.md':os.path.getsize(P+'/SCOPE_ERRATUM.md'),
 'structures':len(os.listdir(P+'/structures')),
 'raw':len(os.listdir(P+'/raw')),
}
print(json.dumps(checks,indent=1))
# csv row counts
import csv
for f in ['candidates.csv','shortlist.csv','benchmark_comparison.csv']:
    rows=list(csv.DictReader(open(P+'/'+f)))
    print(f,'rows',len(rows))
fa=open(P+'/sequences.fasta').read(); print('fasta records',fa.count('>'))
