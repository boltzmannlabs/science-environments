from sci_tools import terminal
url = "https://storage.googleapis.com/boltbio-bz/users/68d12a5de5b6a2fdc0e3c443/Multimer_Structure_Prediction/colabfold_multimer/6af6bb4f87cb4c31f6363620/output.zip?X-Goog-Algorithm=GOOG4-RSA-SHA256&X-Goog-Credential=azurevms%40boltchem-general-324210.iam.gserviceaccount.com%2F20261113%2Fauto%2Fstorage%2Fgoog4_request&X-Goog-Date=20261113T193012Z&X-Goog-Expires=300&X-Goog-SignedHeaders=host&response-content-disposition=inline&X-Goog-Signature=50c941f54edde1c600047dc6b714d838959ea16f98c9dde49fcd50c6b8a52121291bd79836b708c66afd84318c657b4e522a6d9d99ce4126590d02cc694063b978c7570cd58b82ce515be0878af18e2ea1cf1fe846765fb3963b306d406c384476102c6c622243bc6bf3836a17ea4291bc7b08d5a76637f147de24c3661a3de19f693ff1945d77b192251b0eeb4496adfeae68521ad2fa6e9d17c109502dd72e392cc9a2d6cb118b84baa82a4579931eb7b4f436bb5b99b3f2d193b849ab0037da53ec55491591cdfbcf375c297b5bd10f4edc86debe1ae1c0a6128570ff01b67e17a3c6232091d6cdc94feb50774892d66e24c0e5404ff707544bb1b66888c1"
out = terminal(
 f'curl -s -m 240 -w "HTTP %{{http_code}} size %{{size_download}}\\n" -o /tmp/h21.zip "{url}" && '
 'cd /home/boltzmann10/.sci/workspace/outputs && unzip -o -q /tmp/h21.zip -d hcdr123_rank21; '
 'echo "pdb count: $(find hcdr123_rank21 -name \'*_unrelaxed_rank_001_*.pdb\' | wc -l)"; '
 'echo "all pdb: $(find hcdr123_rank21 -name "*.pdb" | wc -l)"; '
 'P=$(find hcdr123_rank21 -name "*_unrelaxed_rank_001_*.pdb" | head -1); '
 'if [ -n "$P" ]; then echo "rank1 pdb: $P"; grep -c "^ATOM" "$P"; else echo "NO RANK1 PDB"; find hcdr123_rank21 -type f | head -20; fi; rm -f /tmp/h21.zip', timeout=300)
print(out["output"][:2500])
