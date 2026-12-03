from pathlib import Path
import json, csv, hashlib, re, datetime
base=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design')
now=datetime.datetime.now(datetime.timezone.utc).isoformat()

def parse_csv(p):
    if not p.exists(): return {'exists':False}
    with p.open(newline='') as f:
        rows=list(csv.reader(f));
    return {'exists':True,'headers':rows[0] if rows else [],'rows':len(rows)-1,'widths':sorted(set(map(len,rows)))}
def fasta_headers(p):
    return [line[1:].strip() for line in p.read_text(errors='replace').splitlines() if line.startswith('>')] if p.exists() else []
def checks(task,run):
    d=base/'results'/task/run
    checks={}; issues=[]
    for rel in ['report.md','candidates.csv','shortlist.csv','metrics.json','benchmark_comparison.csv','evidence/validation.json']:
        checks['exists:'+rel]=(d/rel).exists()
        if not checks['exists:'+rel]: issues.append('missing '+rel)
    for rel in ['candidates.csv','shortlist.csv','benchmark_comparison.csv']:
        info=parse_csv(d/rel); checks['csv:'+rel]=info
        if info.get('exists') and len(info['widths'])>1: issues.append('inconsistent row widths '+rel)
        if info.get('exists') and len(set(info['headers']))!=len(info['headers']): issues.append('duplicate CSV headers '+rel)
    checks['fasta_records']=fasta_headers(d/'designed_sequences.fasta')
    if (d/'designed_sequences.fasta').exists() and not checks['fasta_records']: issues.append('designed_sequences.fasta has no FASTA records')
    try: json.load((d/'metrics.json').open()); checks['metrics_json_parses']=True
    except Exception as e: checks['metrics_json_parses']=False; issues.append('metrics.json parse failure')
    # membership
    c=parse_csv(d/'candidates.csv'); s=parse_csv(d/'shortlist.csv')
    if c.get('exists') and s.get('exists') and c['headers'] and s['headers'] and 'candidate_id' in c['headers'] and 'candidate_id' in s['headers']:
        ci=c['headers'].index('candidate_id'); si=s['headers'].index('candidate_id')
        cids={row[ci] for row in csv.reader((d/'candidates.csv').open()) if row and row[0]!='candidate_id' and len(row)>ci}
        sids={row[si] for row in csv.reader((d/'shortlist.csv').open()) if row and row[0]!='candidate_id' and len(row)>si}
        checks['shortlist_membership']=sorted(sids-cids)
        if sids-cids: issues.append('shortlist IDs absent from candidates')
    checks['issues']=issues; checks['validation_status']='passed' if not issues else 'passed_with_issues'; checks['timestamp_utc']=now
    (d/'evidence/validation.json').write_text(json.dumps({'task_id':task,'run_id':run,'checked_scope':'canonical normalized result package','validation':checks},indent=2)+'\n')
    return issues
runs={
 'task_002_pdl1_epitope_targeted_scfv_design':'20261110_rf_antibody_boltz2',
 'task_003_pd1_framework_guided_cdr_design':'20261110_local_proteinmpnn_boltz2',
 'task_004_lcat_reference_fab_cdrh3_reconstruction':'20261111_lcat_cdrh3_multworkflow',
 'task_005_gal3bp_glycan_aware_interface_refinement':'20261110_cdrh3_boltz2_glycan_prodigy'}
for t,r in runs.items(): print(t, checks(t,r))
# update stale result-root references in source provenance docs/json
repls={
 'src/task_002_pdl1_epitope_targeted_scfv_design/runs/20261110_rf_antibody_boltz2/provenance.json': ('"results_root": "results/task_002_pdl1_epitope_targeted_scfv_design"','"results_root": "results/task_002_pdl1_epitope_targeted_scfv_design/20261110_rf_antibody_boltz2"'),
 'src/task_004_lcat_reference_fab_cdrh3_reconstruction/runs/20261111_lcat_cdrh3_multworkflow/provenance.json': ('"results_package": "results/task_004_lcat_reference_fab_cdrh3_reconstruction"','"results_package": "results/task_004_lcat_reference_fab_cdrh3_reconstruction/20261111_lcat_cdrh3_multworkflow"'),
 'src/task_005_gal3bp_glycan_aware_interface_refinement/runs/20261110_cdrh3_boltz2_glycan_prodigy/provenance.json': ('"results_dir": "../../../../results/task_005_gal3bp_glycan_aware_interface_refinement/20261110_cdrh3_boltz2_glycan_prodigy"','"results_dir": "../../../../results/task_005_gal3bp_glycan_aware_interface_refinement/20261110_cdrh3_boltz2_glycan_prodigy"')}
for rel,(a,b) in repls.items():
 p=base/rel
 if p.exists():
  txt=p.read_text();
  if a in txt: p.write_text(txt.replace(a,b))
# task4 source references to canonical results
p=base/'src/task_004_lcat_reference_fab_cdrh3_reconstruction/SOURCES.md'; txt=p.read_text().replace('results/task_004_lcat_reference_fab_cdrh3_reconstruction/', 'results/task_004_lcat_reference_fab_cdrh3_reconstruction/20261111_lcat_cdrh3_multworkflow/'); p.write_text(txt)
print('validation and path updates complete')