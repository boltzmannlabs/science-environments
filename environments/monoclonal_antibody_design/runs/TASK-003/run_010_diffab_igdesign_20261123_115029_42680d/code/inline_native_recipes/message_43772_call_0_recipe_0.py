import csv, json
from pathlib import Path
R = Path('/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/results/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison')
# 1. benchmark CSV schema + rules
rows = list(csv.DictReader(open(R/'benchmark_comparison.csv')))
assert all(set(['record_class','record_id','tier','workflow','metric','value','unit','direction','evidence_basis','source_locator','notes']) <= set(rows[0]))
from collections import Counter
c = Counter(r['record_class'] for r in rows)
assert c['individual_within_run']==430 and c['comparator_within_run']==16 and c['comparator_published_individual']==2 and c['screening_panel_published']==3 and c['reconstruction_published']==1 and c['historical_context']==2, c
BANNED = {'AUROC','EF1%','campaign_AUC','CDR_H3_AAR','KD','KD_SP'}
assert not [r for r in rows if r['record_class'] in ('individual_within_run','comparator_within_run') and r['metric'] in BANNED]
# comparators never in shortlist
sl = list(csv.DictReader(open(R/'shortlist.csv')))
assert not [r for r in sl if r['candidate_id'].startswith('comparator')]
# 2. candidates join: shortlist ids all present in candidates.csv
cands = {r['candidate_id'] for r in csv.DictReader(open(R/'candidates.csv'))}
assert all(r['candidate_id'] in cands for r in sl)
# 3. fasta pairs = 62 pairs/124 records; every VH has matching VL record
lines = open(R/'designed_sequences.fasta').read().splitlines()
ids = [l[1:].split()[0] for l in lines if l.startswith('>')]
assert len(ids)==124 and sum(1 for i in ids if i.endswith('_VH'))==62 and sum(1 for i in ids if i.endswith('_VL'))==62
assert all(i.replace('_VH','_VL') in ids for i in ids if i.endswith('_VH'))
# 4. run.json sha table matches disk
rj = json.load(open(R/'run.json'))
for name, h in rj['artifact_sha256'].items():
    assert hashlib.sha256((R/name).read_bytes()).hexdigest() == h, name
# 5. metrics.json spot values match metrics.csv
m = json.load(open(R/'metrics.json'))
w2_006 = next(x for x in m['candidates'] if x['candidate_id']=='W2_006')
assert abs(w2_006['best_iptm'] - 0.8221) < 1e-9
print('read-back verification: ALL PASS')
print('W2_006:', {k: w2_006[k] for k in ['best_iptm','epitope_overlap_fraction','cdr_h3l3_plddt','boltz2_iptm']})
print('comparators:', {c['candidate_id']: (c['best_iptm'], c['epitope_overlap_fraction']) for c in m['comparators_within_run']})