import json
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design'
p0 = json.load(open(R+'/.execution/p0_replacement.json'))
# v2 (blocked) already owns the .ver/manifest paths. v3 must use distinct paths; copy to v3 paths.
import shutil, os
mapping = {
 'inputs_external/zenodo/chimera-bench-v1.0.zip.ver': 'inputs_external/zenodo_v3/chimera-bench-v1.0.zip.ver',
 'prep/p0_manifests_v2/complex_features.json': 'prep/p0_manifests_v3/complex_features.json',
 'prep/p0_manifests_v2/structures.json': 'prep/p0_manifests_v2/../p0_manifests_v3/structures.json',
 'prep/p0_manifests_v2/metadata.json': 'prep/p0_manifests_v3/metadata.json',
 'prep/p0_manifests_v2/splits.json': 'prep/p0_manifests_v3/splits.json',
 'inputs_external/zenodo/chimera-bench-repo-README.md.ver': 'inputs_external/zenodo_v3/chimera-bench-repo-README.md.ver',
}
os.makedirs(R+'/inputs_external/zenodo_v3', exist_ok=True)
os.makedirs(R+'/prep/p0_manifests_v3', exist_ok=True)
for o in p0['outputs']:
    o['path'] = mapping[o['path']].replace('p0_manifests_v2/../','')
for src,dst in [(R+'/inputs_external/zenodo/chimera-bench-v1.0.zip.ver', R+'/inputs_external/zenodo_v3/chimera-bench-v1.0.zip.ver'),
                (R+'/prep/p0_manifests_v2/complex_features.json', R+'/prep/p0_manifests_v3/complex_features.json'),
                (R+'/prep/p0_manifests_v2/structures.json', R+'/prep/p0_manifests_v3/structures.json'),
                (R+'/prep/p0_manifests_v2/metadata.json', R+'/prep/p0_manifests_v3/metadata.json'),
                (R+'/prep/p0_manifests_v2/splits.json', R+'/prep/p0_manifests_v3/splits.json'),
                (R+'/inputs_external/zenodo/chimera-bench-repo-README.md.ver', R+'/inputs_external/zenodo_v3/chimera-bench-repo-README.md.ver')]:
    shutil.copy(src,dst)
json.dump(p0, open(R+'/.execution/p0_replacement.json','w'), indent=2)
print('v3 paths:', [o['path'] for o in p0['outputs']])