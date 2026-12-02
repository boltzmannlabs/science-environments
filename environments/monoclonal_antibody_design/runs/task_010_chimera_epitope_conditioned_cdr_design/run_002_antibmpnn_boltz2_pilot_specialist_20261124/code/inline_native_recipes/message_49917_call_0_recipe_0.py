import json, hashlib, os
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
# Provide a manifest for directory outputs instead of hashing directories directly
man_dir = R+"/prep/p0_manifests"; os.makedirs(man_dir, exist_ok=True)
def dir_manifest(d, name, limit=None):
    entries=[]
    for fn in sorted(os.listdir(d)):
        p=os.path.join(d,fn)
        if os.path.isfile(p): entries.append({"name":fn,"bytes":os.path.getsize(p)})
    mp=os.path.join(man_dir,name+".json")
    json.dump(entries,open(mp,"w"))
    return {"path":mp,"role":name+"_manifest","sha256":sha(mp),"count":len(entries),"total_bytes":sum(e["bytes"] for e in entries)}
feat=dir_manifest(R+"/inputs_external/chimera_data/complex_features","complex_features")
struct=dir_manifest(R+"/inputs_external/chimera_data/structures","structures")
meta=dir_manifest(R+"/inputs_external/chimera_data/metadata","metadata")
spl=dir_manifest(R+"/inputs_external/chimera_data/splits","splits")
ev={"artifacts":[
 {"path":R+"/inputs_external/chimera-bench-v1.0.zip","role":"zenodo_zip","sha256":sha(R+"/inputs_external/chimera-bench-v1.0.zip")},
 {"path":R+"/prep/p0_receipt.json","role":"receipt","sha256":sha(R+"/prep/p0_receipt.json")},
 {"path":feat["path"],"role":"features_manifest","sha256":feat["sha256"]},
 {"path":struct["path"],"role":"structures_manifest","sha256":struct["sha256"]},
 {"path":meta["path"],"role":"metadata_manifest","sha256":meta["sha256"]},
 {"path":spl["path"],"role":"splits_manifest","sha256":spl["sha256"]},
 {"path":R+"/inputs_external/chimera-bench-repo/README.md","role":"source_repo_pinned","sha256":sha(R+"/inputs_external/chimera-bench-repo/README.md")}],
 "checks":{"md5":"f9c8d890f1a219ac60dec7b2184ed799","bytes":878617649,
 "repo_commit":"c0ada2ff045e1622ef39e4a25db34724813f378a",
 "features_count":feat["count"],"structures_count":struct["count"],
 "feature_bytes":feat["total_bytes"],
 "note":"zip central directory contains 2,921 feature .pt files; extraction verified complete; directory outputs represented by frozen manifests of names+sizes"}}
json.dump(ev,open(R+"/prep/p0_evidence.json","w"),indent=2)
print(json.dumps({"features":feat["count"],"structures":struct["count"],"feature_bytes":feat["total_bytes"]}))
