from pathlib import Path
import csv,json,datetime,hashlib
base=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design')
runs={'task_002_pdl1_epitope_targeted_scfv_design':'20261110_rf_antibody_boltz2','task_003_pd1_framework_guided_cdr_design':'20261110_local_proteinmpnn_boltz2','task_004_lcat_reference_fab_cdrh3_reconstruction':'20261111_lcat_cdrh3_multworkflow','task_005_gal3bp_glycan_aware_interface_refinement':'20261110_cdrh3_boltz2_glycan_prodigy'}
def csvinfo(p):
 if not p.exists(): return None
 rows=list(csv.reader(p.open())); return rows
for t,r in runs.items():
 d=base/'results'/t/r; issues=[]; checks={}
 for rel in ['report.md','candidates.csv','shortlist.csv','designed_sequences.fasta','metrics.json','benchmark_comparison.csv','structures','evidence/raw','evidence/reference','evidence/mappings']:
  checks['exists:'+rel]=(d/rel).exists();
  if not checks['exists:'+rel]: issues.append('missing '+rel)
 for rel in ['candidates.csv','shortlist.csv','benchmark_comparison.csv']:
  rows=csvinfo(d/rel)
  if rows:
   checks['csv:'+rel]={'header':rows[0],'rows':len(rows)-1,'widths':sorted(set(map(len,rows)))}
   if len(set(map(len,rows)))>1: issues.append('inconsistent row widths '+rel)
 # candidate membership
 c=csvinfo(d/'candidates.csv'); s=csvinfo(d/'shortlist.csv')
 if c and s and 'candidate_id' in c[0] and 'candidate_id' in s[0]:
  ci=c[0].index('candidate_id'); si=s[0].index('candidate_id')
  cids={x[ci] for x in c[1:] if len(x)>ci}; sids={x[si] for x in s[1:] if len(x)>si}; missing=sorted(sids-cids)
  checks['shortlist_membership']={'candidate_count':len(cids),'shortlist_count':len(sids),'missing_ids':missing}
  if missing: issues.append('shortlist IDs absent from candidates: '+','.join(missing))
 # JSON
 for rel in ['metrics.json']:
  try: json.load((d/rel).open()); checks[rel+' parses']=True
  except Exception as e: checks[rel+' parses']=False; issues.append(rel+' parse failure')
 # relative paths in candidate/shortlist fields
 path_issues=[]
 for rel in ['candidates.csv','shortlist.csv']:
  p=d/rel
  if p.exists():
   rows=list(csv.DictReader(p.open()))
   for row in rows:
    for k,v in row.items():
     if k and 'file' in k.lower() and v and not v.startswith('evidence/'):
      if not (d/v).exists(): path_issues.append(f'{rel}:{row.get("candidate_id")}:{v}')
 checks['unresolved_artifact_paths']=path_issues
 issues += ['unresolved artifact paths'] if path_issues else []
 out={'task_id':t,'run_id':r,'validated_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'checked_scope':'canonical normalized result package','validation_status':'passed' if not issues else 'passed_with_issues','checks':checks,'issues':issues}
 (d/'evidence/validation.json').write_text(json.dumps(out,indent=2)+'\n')
 print(t, out['validation_status'], issues)
