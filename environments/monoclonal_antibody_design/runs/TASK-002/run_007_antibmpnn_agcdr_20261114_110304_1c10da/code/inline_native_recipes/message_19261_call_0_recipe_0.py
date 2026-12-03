import json, csv, os
# sync run_003 config + workflow status
p='configs/task_003_pd1_framework_guided_cdr_design/run_003.json'
d=json.load(open(p))
d['status']='blocked'
d['completion_summary']={'last_update':'2026-11-14T19:00:00Z','status':'blocked',
  'reason':'epitope_abgen attempt 2 (doc 6af887559030bff416448286) never returned output (404 under all readable keys); third independent instance of this job type hanging server-side; downstream stages not run; no scientific outputs produced'}
json.dump(d, open(p,'w'), indent=2)
w='src/task_003_pd1_framework_guided_cdr_design/run_003/workflow.md'
t=open(w).read().replace('Status: IN PROGRESS (S1 attempt 2 running).','Status: blocked (S1 attempt 2 never returned output; see results report).')
open(w,'w').write(t)

# run_004: build candidates/shortlist/sequences/benchmark from run_002 outputs + run_004 metrics
r2='results/task_003_pd1_framework_guided_cdr_design/run_002'
r4='results/task_003_pd1_framework_guided_cdr_design/run_004'
c2=list(csv.DictReader(open(f'{r2}/candidates.csv')))
s2=list(csv.DictReader(open(f'{r2}/shortlist.csv')))
# sequences: from run_002 sequences.fasta, restricted to the 5 evaluated + control
want={'PD1T3-069','PD1T3-019','PD1T3-011','PD1T3-038','PD1T3-054','H965'}
seqs={}
cur=None
for line in open(f'{r2}/sequences.fasta'):
    if line.startswith('>'):
        cur=line[1:].split('|')[0].split()[0]
        seqs[cur]=line
    elif cur:
        seqs[cur]+=line
with open(f'{r4}/sequences.fasta','w') as f:
    for k,v in seqs.items():
        if any(w==k or w in k for w in want):
            f.write(v)
# candidates.csv: the 5 ranked candidates evaluated in run_004 (+control row)
m4=list(csv.DictReader(open(f'{r4}/metrics.csv')))
rows=[]
for s in s2:
    rows.append(dict(candidate_id=s.get('candidate_id') or s.get('id'), rank=s.get('rank',''),
                     lane='run_002 shortlist, run_004 interface evaluation', status='evaluated_run004'))
with open(f'{r4}/candidates.csv','w',newline='') as f:
    w=csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
# shortlist.csv: same 5, ordered by run_004 combined evidence (ipSAE sum)
import collections
ipsae=collections.defaultdict(float)
for r in m4:
    if r['metric']=='ipSAE_A_B_asym': ipsae[r['record_id']]+=float(r['value'])
order=sorted([k for k in ipsae if k!='H965_control'], key=lambda k:-ipsae[k])
with open(f'{r4}/shortlist.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['rank','candidate_id','ipSAE_sum_VH_VL','selection_reason'])
    for i,k in enumerate(order):
        w.writerow([i+1,k,round(ipsae[k],3),'ipSAE-sum ranking under matched Boltz2 models (run_002 structures)'])
# benchmark_comparison.csv: run_004 adds prospective interface metrics vs H965 control
with open(f'{r4}/benchmark_comparison.csv','w',newline='') as f:
    w=csv.writer(f)
    w.writerow(['published_metric','published_value','scope','our_metric','our_value','protocol_compatibility','comparison','interpretation'])
    w.writerow(['H965 measured KD','81.6 nM (SPR, paper)','single antibody','Prodigy predicted affinity (raw units), PD1:VH / PD1:VL','-13.1 / -9.7 (control)',
                'prediction vs measurement; raw units not interpreted','not_comparable',
                'Prodigy outputs recorded raw; unit interpretation not asserted; measured KD not re-measured'])
    w.writerow(['H965 measured KD','81.6 nM (SPR, paper)','single antibody','ipSAE A_B_asym, PD1:VH / PD1:VL','0.785 / 0.269 (control)',
                'interface confidence proxy vs measurement','not_comparable',
                'candidates compared to control under identical protocol (run_004 report tables); confidence is not affinity'])
    w.writerow(['n/a — run_004 is evaluation-only','—','—','best candidate PD1T3-019','ipSAE 0.899/0.816; Prodigy -10.9/-10.1',
                'matched preparation, Boltz2 models','inconclusive',
                'PD1T3-019 exceeds control ipSAE on both pairs; Prodigy mixed; computational lead only, no measurement'])
print('run_003 closed; run_004 tables written')
print('run_004 shortlist:', order)
