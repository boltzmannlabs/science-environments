# Final read-back verification against task_011 expected outputs
import json, csv, os
ok=True
def chk(cond, msg):
    global ok
    print(("PASS " if cond else "FAIL ")+msg)
    if not cond: ok=False

# designed_sequences.fasta equivalent = sequences.fasta
seqs={}
name=None
for l in open('results/sequences.fasta'):
    if l.startswith('>'): name=l[1:].strip().split('|')[0]; seqs[name]=''
    else: seqs[name]+=l.strip()
chk(len(seqs)==26, f"sequences.fasta: 26 records (13 members x VH/VL), got {len(seqs)}")
panel=json.load(open('results/raw/boltz2_panel.json'))
chk(all(seqs[p['id']]==p['vh'] for p in panel['panel']), "sequences.fasta VH matches panel exactly")

rows=list(csv.DictReader(open('results/shortlist.csv')))
ranked=[r for r in rows if r['rank']!='']
chk(len(ranked)==8, f"shortlist: 8 ranked entries, got {len(ranked)}")
chk(all(r['exclusion_reason']=='' for r in ranked), "ranked entries have no exclusion reason")
chk(len([r for r in rows if r['exclusion_reason']])==4, "4 non-shortlisted entries carry exclusion reasons")
ids=[r['candidate_id'] for r in rows]
chk(len(ids)==len(set(ids))==12, "12 distinct candidates in shortlist")

m=json.load(open('results/metrics.json'))
chk(m['native_recovery']['hcdr3_scope']['one_shot']==0.5, "metrics.json 1-shot HCDR3 AAR 0.5")
chk(m['native_recovery']['hcdr3_scope']['best_of_100']==0.6875, "metrics.json best-of-100 HCDR3 AAR 0.6875")
chk('caveats' in m and len(m['caveats'])==3, "metrics.json carries 3 caveats")
chk(all(k in m for k in ('metric_definitions','structural_scope','provenance')), "metrics.json has definitions/scope/provenance")

bc=list(csv.DictReader(open('results/benchmark_comparison.csv')))
chk(len(bc)==41, f"benchmark_comparison.csv 41 rows, got {len(bc)}")
abb2=[r for r in bc if 'ABB2' in r['scope'] and r['metric']=='Fv scRMSD (A)']
chk(abb2 and float(abb2[0]['reference_value'])==0.4109, "ABB2 Fv reference 0.4109 present")

cand=list(csv.DictReader(open('results/candidates.csv')))
chk(len(cand)==13, f"candidates.csv 13 rows, got {len(cand)}")
chk(all(c['vl']=='native' for c in cand), "all candidates preserve native VL")
chk(len(os.listdir('results/structures'))==13, "13 structures")
print("\nALL CHECKS:", "PASS" if ok else "FAIL")
