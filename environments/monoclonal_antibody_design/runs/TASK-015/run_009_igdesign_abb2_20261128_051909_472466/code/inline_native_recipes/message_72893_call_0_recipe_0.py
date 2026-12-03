import json, hashlib, datetime
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
PHASE=ROOT+'/alternatives_20261128T170632Z'
p=PHASE+'/configs/design_b.yaml'; c=json.load(open(p))
c['epitope_idxs_or_all']='all'
c['save_path']=PHASE+'/results/il36r_results/raw/design_b_samples.csv'
open(p,'w').write(json.dumps(c,indent=2)+'\n')
print('design_b config sha',hashlib.sha256(open(p,'rb').read()).hexdigest()[:12])
note={'at':datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds'),
 'finding':'Custom IL-36R epitope conditioning (epitope_idxs_or_all=[104,105,106,107,143,144,170,171]) raised AttributeError: module igdesign.structure_utils has no attribute crop (ag_crop_method=custom branch, pdb_antibody.py:221) at pinned HEAD 70431eef.',
 'resolution':'Retained genuine changed hypothesis via new seed 101, budget 4x6x1 and temperature 0.8 with antigen conditioning on ALL chain R; exact custom-epitope conditioning UNAVAILABLE in this checkout. No source modification or gate relaxation. Epitope interface residues preserved as provenance in src/inputs/il36r_interface.json.',
 'blocker_scope':'epitope-restricted conditioning only; global antigen-conditioned DESIGN_B remains executable'}
open(PHASE+'/research/design_b_epitope_blocker.json','w').write(json.dumps(note,indent=2)+'\n')
