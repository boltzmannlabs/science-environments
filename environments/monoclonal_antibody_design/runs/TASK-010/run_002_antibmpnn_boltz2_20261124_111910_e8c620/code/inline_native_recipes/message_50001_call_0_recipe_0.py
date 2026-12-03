import json, hashlib
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
paths=[
 (R+'/inputs_external/zenodo/chimera-bench-v1.0.zip.ver','zenodo_zip'),
 (R+'/prep/p0_manifests_v2/complex_features.json','features_dir'),
 (R+'/prep/p0_manifests_v2/structures.json','structures_dir'),
 (R+'/prep/p0_manifests_v2/metadata.json','metadata_dir'),
 (R+'/prep/p0_manifests_v2/splits.json','splits_dir'),
 (R+'/inputs_external/zenodo/chimera-bench-repo-README.md.ver','source_repo'),
]
ev={"artifacts":[{"path":p,"role":r,"sha256":sha(p)} for p,r in paths],
 "checks":{"md5":"f9c8d890f1a219ac60dec7b2184ed799","bytes":878617649,
 "repo_commit":"c0ada2ff045e1622ef39e4a25db34724813f378a","features_count":2921,"structures_count":2721,
 "note":"P0 executed once (attempt 2396d83a, rc=0); manifests are frozen listings of the extracted dataset directories; zip .ver pointer carries target md5+sha256"}}
json.dump(ev,open(R+'/prep/p0_evidence_v2.json','w'),indent=2)
print('ok')
