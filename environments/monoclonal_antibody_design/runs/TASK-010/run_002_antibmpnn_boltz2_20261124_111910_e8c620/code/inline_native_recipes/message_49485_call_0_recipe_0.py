import hashlib, json, os, sys
root = sys.argv[1]
ie = os.path.join(root, 'inputs_external')
out = {
 'stage': 'P0_input_acquisition',
 'zip': {'path': ie+'/chimera-bench-v1.0.zip', 'bytes': os.path.getsize(ie+'/chimera-bench-v1.0.zip'),
         'md5': hashlib.md5(open(ie+'/chimera-bench-v1.0.zip','rb').read()).hexdigest()},
 'repo_commit': os.popen('git -C '+ie+'/chimera-bench-repo rev-parse HEAD').read().strip(),
 'features_count': len(os.listdir(ie+'/chimera_data/complex_features')),
 'structures_count': len(os.listdir(ie+'/chimera_data/structures')),
}
os.makedirs(os.path.join(root,'prep'), exist_ok=True)
json.dump(out, open(os.path.join(root,'prep','p0_receipt.json'),'w'), indent=2)
print(json.dumps(out))
