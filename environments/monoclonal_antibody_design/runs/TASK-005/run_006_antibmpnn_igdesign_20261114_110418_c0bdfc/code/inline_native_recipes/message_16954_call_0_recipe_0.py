import zipfile, json, os
out = "/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_005_gal3bp_glycan_aware_interface_refinement/gal3bp_w1_ref_complex/outputs"
for z in ["pdbs_outputs.zip","outputs.zip"]:
    p=f"{out}/{z}"
    print(f"== {z} ({os.path.getsize(p)} bytes)")
    zf = zipfile.ZipFile(p)
    for n in zf.namelist(): print("  ", n, zf.getinfo(n).file_size)
    zf.extractall(f"{out}/extracted")
# inspect confidences
for root,d,fs in os.walk(f"{out}/extracted"):
    for f in fs:
        if f.endswith(".json") and ("confidence" in f or "summary" in f):
            j=json.load(open(os.path.join(root,f)))
            print(os.path.join(root,f).replace(out,''), json.dumps(j)[:400])