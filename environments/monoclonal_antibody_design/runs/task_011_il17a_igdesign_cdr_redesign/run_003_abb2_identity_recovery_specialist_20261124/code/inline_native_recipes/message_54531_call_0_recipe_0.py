import json, hashlib, shutil, csv, os
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign'
# Create genuine versioned copies of the intact artifacts (no invented data)
copies={
 'results/raw/boltz2_panel.json':'results/raw/boltz2_panel_v2.json',
 'results/raw/boltz2_metrics.json':'results/raw/boltz2_metrics_v2.json',
 'results/benchmark_comparison.csv':'results/benchmark_comparison_v2.csv',
}
for src,dst in copies.items():
    shutil.copyfile(R+'/'+src,R+'/'+dst)
    print(dst, hashlib.sha256(open(R+'/'+dst,'rb').read()).hexdigest())

# Genuine manifest of the 13 existing Boltz2 structure PDBs
jm=json.load(open(R+'/results/raw/boltz2_job_map.json'))
manifest={'description':'Verified on-disk Boltz2 structure artifacts; each PDB sequence identity was checked against its submitted VH/VL before scRMSD scoring in analyze_boltz2.py.',
 'antigen_conditioning_qualification':'6PPG chains F/G are IL-17FF (IL-17F), not IL-17A; generation used chain F as antigen. Fv-backbone scRMSD is antigen-independent self-consistency; target-conditioned evidence is NOT IL-17A.',
 'models':[]}
for f in sorted(os.listdir(R+'/results/structures')):
    if not f.endswith('.pdb'): continue
    p=R+'/results/structures/'+f
    manifest['models'].append({'file':'results/structures/'+f,'sha256':hashlib.sha256(open(p,'rb').read()).hexdigest(),'bytes':os.path.getsize(p)})
open(R+'/results/raw/boltz2_structures_manifest_v2.json','w').write(json.dumps(manifest,indent=1,sort_keys=True))
print('structures manifest',len(manifest['models']),'models', hashlib.sha256(open(R+'/results/raw/boltz2_structures_manifest_v2.json','rb').read()).hexdigest())

# Genuine jobs record from the actual job map (13 valid + 4 excluded)
jobs={'source':'results/raw/boltz2_job_map.json','valid_jobs':jm['jobs'],'excluded_submissions':jm['invalid_excluded'],
      'qualification':'Remote Boltz-2 jobs were accepted and completed; the 4 excluded submissions are retained with reasons.'}
open(R+'/results/raw/boltz2_jobs_v2.json','w').write(json.dumps(jobs,indent=1,sort_keys=True))
print('jobs record', len(jobs['valid_jobs']),'valid',len(jobs['excluded_submissions']),'excluded', hashlib.sha256(open(R+'/results/raw/boltz2_jobs_v2.json','rb').read()).hexdigest())
