import zipfile, os, json
INP = "inputs"
os.makedirs(INP + "/prodigy_flat", exist_ok=True)
jobs = {"REFERENCE": INP + "/boltz2_reference/pdbs_outputs.zip"}
for cid in sorted(os.listdir(INP + "/boltz2_candidates")):
    p = INP + "/boltz2_candidates/" + cid + "/pdbs_outputs.zip"
    if os.path.exists(p): jobs[cid] = p
for cid, zp in jobs.items():
    z = zipfile.ZipFile(zp)
    out = INP + "/prodigy_flat/%s_flat.zip" % cid
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as zo:
        for n in z.namelist():
            if n.endswith(".pdb"):
                zo.writestr(os.path.basename(n), z.read(n))
    print(cid, "->", out, zipfile.ZipFile(out).namelist())
