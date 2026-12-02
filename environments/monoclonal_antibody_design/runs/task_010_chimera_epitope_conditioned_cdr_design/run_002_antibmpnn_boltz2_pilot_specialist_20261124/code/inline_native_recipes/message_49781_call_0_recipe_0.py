import zipfile, os
z = zipfile.ZipFile('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/inputs_external/chimera-bench-v1.0.zip')
names = z.namelist()
feat = [n for n in names if n.startswith('chimera-bench-v1.0/complex_features/') and n.endswith('.pt')]
print('zip feature .pt count:', len(feat))
ext_dir = '/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/inputs_external/chimera_data/complex_features'
ext = set(os.listdir(ext_dir))
print('extracted count:', len(ext))
zset = {os.path.basename(n) for n in feat}
missing = zset - ext
print('missing from extraction:', len(missing), sorted(missing)[:5])