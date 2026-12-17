"""Save verified rollback QC and the concrete production implementation gate."""
from pathlib import Path
import csv,json,hashlib,datetime
R=Path(__file__).resolve().parents[1];O=R/'analysis/end_to_end_resume';O.mkdir(exist_ok=True)
D=Path('<external validation workspace>/molprobity_6b00483a4eb6cc87f0e2287a')
qc=json.loads((R/'analysis/clash_rollback_structural_final/static_qc_and_geometry.json').read_text())
rollback=json.loads((R/'prepared/clash_rollback/rollback_log.json').read_text())
manifest=json.loads((D/'manifest.json').read_text())
with (D/'candidate_summary.csv').open() as f:rows=list(csv.DictReader(f))
with (D/'invalid_candidates.csv').open() as f:invalid=list(csv.DictReader(f))
assert len(rows)==1 and not invalid and manifest['counts']['measured']==1
row=rows[0];assert row['candidate_id']=='W1_clash_rollback'
assert manifest['input_path']=='users/6908525f989512db60f7be03/1795180591721/W1_clash_rollback.pdb'
assert hashlib.sha256(Path(rollback['output']).read_bytes()).hexdigest()==rollback['output_sha256']
assert int(row['rotamer_outliers'])==rollback['rotamer_outliers_local']
assert int(row['ramachandran_outliers'])==rollback['ramachandran_outliers_local']
assert len(qc['disulfide_bonds'])==4 and not qc['chiral_sign_flags'] and not qc['beta_chirality_flags']
rows_cmp=[]
for key in ['rotamer_outliers','num_clashes','clashscore','ramachandran_outliers','bond_outliers','angle_outliers','cbeta_outliers','cis_nonproline','twisted_peptides','cablam_outliers']:
    values=[]
    for job in ['6b00303b4eb6cc87f0e22045','6b003d6f8113790ff9a8bdd2','6b00483a4eb6cc87f0e2287a']:
        with (D.parent/('molprobity_'+job)/'candidate_summary.csv').open() as f:values.append(next(csv.DictReader(f))[key])
    rows_cmp.append(dict(zip(['metric','cctbx_before_rotamer_repair','all_targeted_rotamers','clash_rollback'],[key,*values])))
with (D/'preparation_branch_comparison.csv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(rows_cmp[0]));w.writeheader();w.writerows(rows_cmp)
evidence={'Boltzmann':'Matching molecular-dynamics module was read in full; MDS_openMM and MDS_Gromacs have no documented coupled constant-pH/GaMD controls or synchronized titration/boost output contract. Catalog text search for constant-pH/GaMD terms returned no matches. additionalProperties does not establish a supported hidden implementation.','ToolUniverse':'Keyword discovery returned generic package information, not coupled execution. Regex constant.?pH|CpHMD|GaMD|Gaussian.accelerated found zero matches in both tool names and descriptions.','repository_discovery':[{'query':'"constant pH" GaMD','HTTP_status':200,'repository_count':0},{'query':'CpHMD GaMD','HTTP_status':200,'repository_count':0}],'scope_caveat':'These searches establish no runnable verified implementation in the inspected interfaces, not that the method is universally unavailable. No papers, supplements or case outcome material were searched.','missing_input':'Maintained executable/package, API specification or implementation documentation that establishes the coupled Hamiltonian and consistent estimator. The clarification dialog timed out without an answer.','prohibited_substitutions':['ordinary fixed-charge MD presented as constant-pH sampling','separately available GaMD/CpH packages assumed to establish a valid coupling','invented titration calibration or MC-history reweighting']}
(O/'production_capability_gate.json').write_text(json.dumps(evidence,indent=2)+'\n')
paths=[Path(rollback['output']),R/'prepared/clash_rollback/rollback_log.json',R/'prepared/clash_rollback/selection_policy.json',R/'analysis/rollback_clash_regressions.py',R/'analysis/validate_clash_rollback.py',R/'analysis/finalize_end_to_end_resume.py',R/'analysis/clash_rollback_structural_final/static_qc_and_geometry.json',O/'production_capability_gate.json',D/'candidate_summary.csv',D/'invalid_candidates.csv',D/'validation_outliers.csv',D/'manifest.json',D/'preparation_branch_comparison.csv']
record={'updated_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'status':'INCOMPLETE','MD_authorization':'User explicitly requested run till end; previous MD deferral superseded','MD_status':'AUTHORIZED_BLOCKED_MISSING_VALIDATED_COUPLED_IMPLEMENTATION','current_preparation_candidate':rollback['output'],'production_ready':False,'candidate_selection':'Rollback branch retains nine repairs, reverts six implicated in new atom-identified clash pairs, and returns reported clashes to the pre-repair count. No pH score or expected outcome used.','static_repairs':rollback,'independent_validation':{'job_name':'Mol_Probity','doc_id':'6b00483a4eb6cc87f0e2287a','experiment_name':'MolProbity - 20261120-131639Z - 8e5bd2','status':'SUCCESS_ARTIFACTS_VERIFIED','execution_mode':'measurement_only','result':row,'native_directory':str(D)},'local_QC':qc,'production_gate':evidence,'production_ns_executed':0,'pH_specific_results_available':False,'remaining_stages':['Verified coupled implementation and matched physical-model configuration','Matched explicit-solvent system preparation','Constant-pH NVT/NPT and enhanced-sampling equilibration','All prescribed enhanced and conventional constant-pH replicas','Per-frame coordinates, valid reweighting, pH-specific PMFs, basin populations and uncertainty'],'artifact_sha256':{str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}}
(O/'checkpoint.json').write_text(json.dumps(record,indent=2)+'\n')
for p,sha in record['artifact_sha256'].items():assert hashlib.sha256(Path(p).read_bytes()).hexdigest()==sha
print(json.dumps({'checkpoint':str(O/'checkpoint.json'),'candidate':rollback['output'],'job_id':record['independent_validation']['doc_id'],'verified_native_measured_candidates':len(rows),'invalid_candidates':len(invalid),'rotamer_outliers':int(row['rotamer_outliers']),'clashes':int(row['num_clashes']),'MD_status':record['MD_status'],'verified_artifact_hashes':len(paths)},indent=2))
