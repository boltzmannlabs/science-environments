import json, copy
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design'
plan = json.load(open(R+'/.execution/plan_v1.json'))
new = copy.deepcopy(plan)
p0 = [s for s in new['stages'] if s['id']=='P0_input_acquisition'][0]
# Replacement must preserve output count and roles/order (7 outputs original):
# roles were: zenodo_zip, features_dir, structures_dir, metadata_dir, splits_dir, source_repo
# Original had 6 outputs. Keep 6 with same roles but point 'dir' roles at manifest files.
orig_roles = [o['role'] for o in plan['stages'][0]['outputs'] if True]
p0_out = plan['stages'][0]['outputs']
print('orig outputs:', json.dumps(p0_out, indent=1))
# build replacement preserving roles/order:
new_outputs = []
path_by_role = {
 'zenodo_zip': 'inputs_external/chimera-bench-v1.0.zip',
 'features_dir': 'prep/p0_manifests/complex_features.json',
 'structures_dir': 'prep/p0_manifests/structures.json',
 'metadata_dir': 'prep/p0_manifests/metadata.json',
 'splits_dir': 'prep/p0_manifests/splits.json',
 'source_repo': 'inputs_external/chimera-bench-repo/README.md',
}
for o in p0_out:
    n = dict(o)
    n['path'] = path_by_role[o['role']]
    new_outputs.append(n)
# new stage id
p0['id'] = 'P0_input_acquisition_v2'
p0['outputs'] = new_outputs
json.dump(p0, open(R+'/.execution/p0_replacement.json','w'), indent=2)
print('replacement outputs:', [o['path'] for o in new_outputs])