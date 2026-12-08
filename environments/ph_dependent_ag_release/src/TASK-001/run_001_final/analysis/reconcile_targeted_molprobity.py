"""Reconcile the user-supplied completed job with the exact previous upload."""
from pathlib import Path
import json,csv,hashlib,datetime
R=Path(__file__).resolve().parents[1]
OUT=Path('<external validation workspace>/molprobity_6b003d6f8113790ff9a8bdd2')
BEFORE=OUT.parent/'molprobity_6b00303b4eb6cc87f0e22045'
old=json.loads((R/'analysis/residual_review/molprobity_submission_unknown.json').read_text())
manifest=json.loads((OUT/'manifest.json').read_text())
with (OUT/'candidate_summary.csv').open() as f:rows=list(csv.DictReader(f))
with (OUT/'invalid_candidates.csv').open() as f:invalid=list(csv.DictReader(f))
with (BEFORE/'candidate_summary.csv').open() as f:before=list(csv.DictReader(f))
assert manifest['input_path']==old['experiment_data']['input_path']
assert manifest['counts']=={'invalid':0,'measured':1,'passed':0,'rejected':0,'total':1}
assert len(rows)==1 and not invalid and len(before)==1
row=rows[0];assert row['candidate_id']=='W1_targeted_rotamers' and row['status']=='measured'
assert int(row['residue_count'])==430 and int(row['atom_count'])==3263
assert hashlib.sha256(Path(old['local_input']).read_bytes()).hexdigest()==old['local_input_sha256']
metrics=['rotamer_outliers','ramachandran_outliers','num_clashes','clashscore','cbeta_outliers','bond_outliers','angle_outliers','cis_nonproline','twisted_peptides','cablam_outliers']
comparison=[]
for key in metrics:
    a=float(before[0][key]);b=float(row[key]);comparison.append({'metric':key,'before':a,'after':b,'change':b-a,'before_job_id':'6b00303b4eb6cc87f0e22045','after_job_id':'6b003d6f8113790ff9a8bdd2'})
with (OUT/'comparison_with_preceding_candidate.csv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(comparison[0]));w.writeheader();w.writerows(comparison)
record={'updated_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'job_name':'Mol_Probity','doc_id':'6b003d6f8113790ff9a8bdd2','doc_id_provenance':'Explicitly supplied by user in clarification dialog; status tool confirmed terminal Success','status':'SUCCESS_ARTIFACTS_VERIFIED','input_identity':'Native manifest input_path exactly matches prior uploaded storage reference; local input hash matches original upload record','local_input':old['local_input'],'input_sha256':old['local_input_sha256'],'supersedes_unknown_outcome_record':str(R/'analysis/residual_review/molprobity_submission_unknown.json'),'remote_resubmissions_this_request':0,'results':row,'native_artifacts_directory':str(OUT),'comparison':comparison,'production_ready':False,'interpretation':'Measurement-only execution is complete. Rotamer outliers improved but all-atom clashes increased, so the candidate is not automatically promoted. Local heavy-atom packing guards did not prevent hydrogen-aware clashes. No MD or pH-specific ensemble result is implied.','artifact_sha256':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in OUT.iterdir() if p.is_file() and p.suffix in ['.csv','.json']}}
(OUT/'reconciliation.json').write_text(json.dumps(record,indent=2)+'\n')
print(json.dumps({'record':str(OUT/'reconciliation.json'),'native_input_matches_previous_submission':True,'measured':len(rows),'invalid':len(invalid),'results':row,'clashscore_rounded':round(float(row['clashscore']),2),'resubmissions':0},indent=2))
