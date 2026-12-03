import urllib.request, zipfile, io, json, os
links = {
 "pdb_zip": "https://storage.googleapis.com/boltbio-bz/users/68d12a5de5b6a2fdc0e3c443/Boltz2/boltz_structure_prediction/6af844cd9de6b44b075d7a93/pdbs_outputs.zip?X-Goog-Algorithm=GOOG4-RSA-SHA256&X-Goog-Credential=azurevms%40boltchem-general-324210.iam.gserviceaccount.com%2F20261114%2Fauto%2Fstorage%2Fgoog4_request&X-Goog-Date=20261114T113637Z&X-Goog-Expires=300&X-Goog-SignedHeaders=host&response-content-disposition=inline&X-Goog-Signature=594751b8ff0878ecac6b5714b1cc855c48646619f2711b0839049b96ea517011559e2ddee733dc58b64c5c02de101e8f769fdcf36b341880a2cad4ae5e99c09accd60225698f0bff2a479c4c2b61c769b12f9ae6e62a054d611a518ff9da3e992765db042b27e45ecd3563248ca4d6b3b4bb942e9c8fe65105386fc2f6975ea0933962b688a313191b1207bdc2973ac7a880a1183ef0824c9176440cc781b864b95dc580af882e310fcf9e18dd880c7b207580873a57b8845a84747dd88cba779094e4bd51a54e02cb39fb3096ccef7814d29b37eea373e5f98386a1c3143bd78715600e8b2addf7d0dfcd8a222c0755239f1b5e55c80bd71f46b71525d1a8c6",
 "csv_path": "https://storage.googleapis.com/boltbio-bz/users/68d12a5de5b6a2fdc0e3c443/Boltz2/boltz_structure_prediction/6af844cd9de6b44b075d7a93/paths.csv?X-Goog-Algorithm=GOOG4-RSA-SHA256&X-Goog-Credential=azurevms%40boltchem-general-324210.iam.gserviceaccount.com%2F20261114%2Fauto%2Fstorage%2Fgoog4_request&X-Goog-Date=20261114T113637Z&X-Goog-Expires=300&X-Goog-SignedHeaders=host&response-content-disposition=inline&X-Goog-Signature=2ad0c3f436c8cf00816a32738b6f67acc7aeee6fb774b521c4b7ab229e06951f6e208892e1859e19d0f492feedca4f3685d95e33028775b00b741beceb3e579896cecb0508d82508a2566b50b3bbe12f2b5cb979df4952659dd41f78f25b00fd5b192fb797343866c40181e0ba0b4745643dd59d41f4777d24f9f9d155b5e03e541003add2b96ea5851c73d06bbd331da8c510d0c80a7f3a37a31dcf4220ef40078cba1b1c1176630c0fcb928b34a13c8716533b1acaeeccb3149552034cfb4fbc3f15883604de458283b06354f4eb3a575bbf8aa78e426a7649f994123b545213d10ca9a69aa5522729f658d6924afc9a16e36fe53cd0129c0ea",
 "zip_path": "https://storage.googleapis.com/boltbio-bz/users/68d12a5de5b6a2fdc0e3c443/Bolt2/placeholder.zip"
}
# fix zip_path: re-paste actual
links["zip_path"] = "https://storage.googleapis.com/boltbio-bz/users/68d12a5de5b6a2fdc0e3c443/Boltz2/boltz_structure_prediction/6af844cd9de6b44b075d7a93/outputs.zip?X-Goog-Algorithm=GOOG4-RSA-SHA256&X-Goog-Credential=azurevms%40boltchem-general-324210.iam.gserviceaccount.com%2F20261114%2Fauto%2Fstorage%2Fgoog4_request&X-Goog-Date=20261114T113637Z&X-Goog-Expires=300&X-Goog-SignedHeaders=host&response-content-disposition=inline&X-Goog-Signature=3ce623b84bb15d5e9d4a96a73b2b9f32eb6a31233dd1e217fd5b84e1bc39754356754d81a7afba2220cdb122760a4a739a464fb64ed70dd1704a2522449fec4015ec379eb0486378886605128c355f6f125cdc3157771dca601da12b47a81ae7df569583d9f140f01d1ebc1907033efe07907cffceb3da634f7dcec8e43fb68b8153c0292982875752617dbc6329fbdbb89928f6cede6c792dd7d700365dcd50d5b40a40a3fa76c98686e8ad31819dedcfc4fe39906e0d30668a254cd69fb676c004a96ec223decdb469994acd85099fca94f21c6c79bf28592c5faf6b501b560d5c193035775bf27f6e2fd030c3b2c1a04f1fbc77f6e7e07f827f3afa09100"
out = "/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_005_gal3bp_glycan_aware_interface_refinement/gal3bp_w1_ref_complex/outputs"
os.makedirs(out, exist_ok=True)
for k,u in links.items():
    try:
        data = urllib.request.urlopen(u, timeout=120).read()
        fn = f"{out}/{k}" + (".zip" if "zip" in k else ".csv")
        open(fn,"wb").write(data)
        print(k, "bytes", len(data), "->", fn)
        if k=="pdb_zip":
            z = zipfile.ZipFile(io.BytesIO(data)); names=z.namelist()
            print("  members:", names)
            z.extractall(f"{out}/pdbs")
        if k=="csv_path":
            print("  csv head:", data.decode()[:300])
    except Exception as e:
        print(k, "FAILED:", str(e)[:200])
# also list what got extracted
for root,d,fs in os.walk(f"{out}/pdbs"):
    for f in fs: print("extracted:", os.path.join(root,f))