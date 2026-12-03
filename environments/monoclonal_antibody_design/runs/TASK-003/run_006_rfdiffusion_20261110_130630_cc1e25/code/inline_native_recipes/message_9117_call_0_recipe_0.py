from pathlib import Path
import csv,json,datetime,re
base=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design')
runs={'task_002_pdl1_epitope_targeted_scfv_design':'20261110_rf_antibody_boltz2','task_003_pd1_framework_guided_cdr_design':'20261110_local_proteinmpnn_boltz2','task_004_lcat_reference_fab_cdrh3_reconstruction':'20261111_lcat_cdrh3_multworkflow','task_005_gal3bp_glycan_aware_interface_refinement':'20261110_cdrh3_boltz2_glycan_prodigy'}
for t,r in runs.items():
 d=base/'results'/t/r; issues=[]; checks={}
 for rel in ['report.md','candidates.csv','shortlist.csv','designed_sequences.fasta','metrics.json','benchmark_comparison.csv','structures','evidence/raw','evidence/reference','evidence/mappings','evidence/validation.json']:
  if not (d/rel).exists(): issues.append('missing '+rel)
 for rel in ['candidates.csv','shortlist.csv','benchmark_comparison.csv']:
  p=d/rel
  if p.exists():
   rows=list(csv.reader(p.open()));
   if rows and len({len(x) for x in rows})>1: issues.append('inconsistent widths '+rel)
 c=d/'candidates.csv'; s=d/'shortlist.csv'
 if c.exists() and s.exists():
  cr=list(csv.DictReader(c.open())); sr=list(csv.DictReader(s.open()))
  if cr and sr and 'candidate_id' in cr[0] and 'candidate_id' in sr[0]:
   missing=sorted({x['candidate_id'] for x in sr}-{x['candidate_id'] for x in cr});
   if missing: issues.append('shortlist IDs absent: '+','.join(missing))
 try: json.load((d/'metrics.json').open())
 except: issues.append('metrics JSON invalid')
 path_issues=[]
 for rel in ['candidates.csv','shortlist.csv']:
  p=d/rel
  if p.exists():
   for row in csv.DictReader(p.open()):
    for k,v in row.items():
     if k and 'file' in k.lower() and v and not v.startswith('evidence/') and not (d/v).exists(): path_issues.append(v)
 if path_issues: issues.append('unresolved paths: '+','.join(sorted(set(path_issues))))
 out={'task_id':t,'run_id':r,'validated_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'validation_status':'passed' if not issues else 'passed_with_issues','issues':issues,'counts':{'candidate_rows':sum(1 for _ in csv.DictReader((d/'candidates.csv').open())) if (d/'candidates.csv').exists() else 0,'shortlist_rows':sum(1 for _ in csv.DictReader((d/'shortlist.csv').open())) if (d/'shortlist.csv').exists() else 0,'fasta_headers':sum(1 for line in (d/'designed_sequences.fasta').read_text(errors='ignore').splitlines() if line.startswith('>')) if (d/'designed_sequences.fasta').exists() else 0}}
 (d/'evidence/validation.json').write_text(json.dumps(out,indent=2)+'\n')
 print(t, out['validation_status'], issues, out['counts'])
# stale flat path scan in assigned task src/results excluding legacy records and guide
patterns=['results/task_002_pdl1_epitope_targeted_scfv_design/`','results/task_003_pd1_framework_guided_cdr_design/evidence/','results/task_004_lcat_reference_fab_cdrh3_reconstruction/`','results/task_005_gal3bp_glycan_aware_interface_refinement/structures/']
for pat in patterns:
 hits=[]
 for t in runs:
  for root in [base/'src'/t,base/'results'/t]:
   for p in root.rglob('*'):
    if p.is_file():
     try:
      if pat in p.read_text(errors='ignore'): hits.append(str(p.relative_to(base)))
     except: pass
 print('stale',pat,sorted(set(hits))[:10])