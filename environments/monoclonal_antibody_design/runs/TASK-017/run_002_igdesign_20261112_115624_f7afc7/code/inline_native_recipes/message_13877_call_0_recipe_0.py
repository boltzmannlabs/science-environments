from sci_tools import terminal
url = "https://storage.googleapis.com/boltbio-bz/users/68d12a5de5b6a2fdc0e3c443/Multimer_Structure_Prediction/colabfold_multimer/6af6bb1c9a6c9ab9e9fe4936/output.zip?X-Goog-Algorithm=GOOG4-RSA-SHA256&X-Goog-Credential=azurevms%40boltchem-general-324210.iam.gserviceaccount.com%2F20261113%2Fauto%2Fstorage%2Fgoog4_request&X-Goog-Date=20261113T075301Z&X-Goog-Expires=300&X-Goog-SignedHeaders=host&response-content-disposition=inline&X-Goog-Signature=5f5f4e79199e20ab5c51f36b1ae8d2eb67627c434e364b713a02ef460a78a14c6bdf9795de0cefb88fd04326a90c50772a85581c7e4abafc0454a457005b39b219cc03318641ac4ec01c95de7d137d0b38af420878452f95ceca572805cc36f209e282e75dd4a9751b254fc34b9d95089079aa44c7d4d9c6a9d7a1ddc7c3b2b23d6c152b15f20f373a5ca445705f342ae3763fedea970163bbf0edeb07f0dfa2bdb8bba08ac21e463fef700b54b2345e2495b0d1634143a221ffed2b302e8871842f871394f2854a187ec7f13bcf5ead2c5a23e18abddd3dd2bb075bce969ffbc16225486c5bc8a5851623af8a2026f416024ff896827d6c67fcbc5b79b19694"
out = terminal(
 f'curl -s -m 240 -w "HTTP %{{http_code}} size %{{size_download}}\\n" -o /tmp/r5.zip "{url}" && '
 'cd /home/boltzmann10/.sci/workspace/outputs && unzip -o -q /tmp/r5.zip -d hcdr3_only_rank5 && '
 'find hcdr3_only_rank5 -name "*_unrelaxed_rank_001_*.pdb" | wc -l && rm -f /tmp/r5.zip', timeout=300)
print(out["output"])
