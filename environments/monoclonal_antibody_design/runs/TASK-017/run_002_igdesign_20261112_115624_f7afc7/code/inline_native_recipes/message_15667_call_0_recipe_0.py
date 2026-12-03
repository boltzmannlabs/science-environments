from sci_tools import terminal
url = "https://storage.googleapis.com/boltbio-bz/users/68d12a5de5b6a2fdc0e3c443/Multimer_Structure_Prediction/colabfold_multimer/6af6bb7f151859e2f5a9ef02/output.zip?X-Goog-Algorithm=GOOG4-RSA-SHA256&X-Goog-Credential=azurevms%40boltchem-general-324210.iam.gserviceaccount.com%2F20261113%2Fauto%2Fstorage%2Fgoog4_request&X-Goog-Date=20261113T193120Z&X-Goog-Expires=300&X-Goog-SignedHeaders=host&response-content-disposition=inline&X-Goog-Signature=0daa3e8b91755d9e7b4dce8169c131236548999d93984d4610794320ee7b961b54d85e05f83095bd5dab02e44f13db9c61adc76c1760d2f518d2f9ff34a4c2bf4bc45e59a6a0262d81e47281d0789886409bc84b7ea677dbb6c16cb3aee99c6d9060813cc8aece41c41fd7ace73db0fa422d580a35b946ed7a40c9efb9e196a0d086680b8a87d9e10ef1c90f593d5017ee7fae065de2a573010c410e7fc40bd6aef8a39b6c5eb340041d56f201ee750c79d8a6b1b6e7f0cade7eb9c1285c5478ebc2d7c4e00fdafec460d38b09f38afb207414cae4818e4bcffa177543cac0b264c92d374265727d28ea4daf49e7dd59705feeedbd61b6991ff906eae1c34ceb"
out = terminal(
 f'curl -s -m 240 -w "HTTP %{{http_code}} size %{{size_download}}\\n" -o /tmp/h24.zip "{url}" && '
 'cd /home/boltzmann10/.sci/workspace/outputs && unzip -o -q /tmp/h24.zip -d hcdr123_rank24; '
 'echo "rank1: $(find hcdr123_rank24 -name \'*_unrelaxed_rank_001_*.pdb\' | wc -l)"; rm -f /tmp/h24.zip', timeout=300)
print(out["output"])
