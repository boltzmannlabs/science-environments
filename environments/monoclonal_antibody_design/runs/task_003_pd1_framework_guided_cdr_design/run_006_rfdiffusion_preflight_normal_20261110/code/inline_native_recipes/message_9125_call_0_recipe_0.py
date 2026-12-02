from pathlib import Path
import hashlib,json,datetime
base=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design')
runs={'task_002_pdl1_epitope_targeted_scfv_design':'20261110_rf_antibody_boltz2','task_003_pd1_framework_guided_cdr_design':'20261110_local_proteinmpnn_boltz2','task_004_lcat_reference_fab_cdrh3_reconstruction':'20261111_lcat_cdrh3_multworkflow','task_005_gal3bp_glycan_aware_interface_refinement':'20261110_cdrh3_boltz2_glycan_prodigy'}
for t,r in runs.items():
 d=base/'results'/t/r; records=[]
 for p in d.rglob('*'):
  if p.is_file() and 'evidence/validation.json' not in str(p):
   h=hashlib.sha256(p.read_bytes()).hexdigest()
   rel=str(p.relative_to(d))
   records.append({'new_path':f'results/{t}/{r}/{rel}','sha256':h})
 manifest={'task_id':t,'run_id':r,'created_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'note':'Files were relocated from the pre-normalized task-level package into this canonical run package. Current checksums verify the retained bytes; original paths are described in the task README and execution record.','files':records}
 p=d/'evidence/mappings/relocation_manifest.json'; p.write_text(json.dumps(manifest,indent=2)+'\n')
 print(t,len(records))