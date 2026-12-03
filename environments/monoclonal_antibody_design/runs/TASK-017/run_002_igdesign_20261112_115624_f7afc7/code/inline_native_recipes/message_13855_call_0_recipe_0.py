from sci_tools import terminal
url = "https://storage.googleapis.com/boltbio-bz/users/68d12a5de5b6a2fdc0e3c443/Multimer_Structure_Prediction/colabfold_multimer/6af6baba151859e2f5a9eec9/output.zip?X-Goog-Algorithm=GOOG4-RSA-SHA256&X-Goog-Credential=azurevms%40boltchem-general-324210.iam.gserviceaccount.com%2F20261113%2Fauto%2Fstorage%2Fgoog4_request&X-Goog-Date=20261113T075101Z&X-Goog-Expires=300&X-Goog-SignedHeaders=host&response-content-disposition=inline&X-Goog-Signature=1b0c0ab5de0c478d3ae0f928dac6193bf335da9caa13861bf1b0085eb3ef370ae132610fe53f63416316a5f29a50af6fe7e11969610e59b399e5116f97b4dbaeb11de10f8e6a4f1773bf74a0c25cf46482da8aea2c8e15b2d406803004bef5ef95749745bae4b14268b97009a010c59d9c5973bf7537be6fb7d1e2dd2c95ebf3e7198f2fc3e2fa992a5b14cfabb398067dbf07c7afe79565738b6075b6b3e45e1d1ebabb1c3990d7af11e40a5bfed467126c73ddbd01bb74a0178a0a5f12e945cc5730edc35452cbb1511542a1c5ed9ab1d8ae05c2e898de2f8e2a42a0893b500fe9fd7f527e5f36c80a52b20ee904014b819175431189385d4eafb15b3efefe"
out = terminal(
 f'curl -s -m 240 -w "HTTP %{{http_code}} size %{{size_download}}\\n" -o /home/boltzmann10/.sci/workspace/outputs/hcdr3_only_rank1.zip "{url}" && '
 'cd /home/boltzmann10/.sci/workspace/outputs && unzip -o -q hcdr3_only_rank1.zip -d hcdr3_only_rank1 && '
 'find hcdr3_only_rank1 -name "*_unrelaxed_rank_001_*.pdb" | wc -l', timeout=300)
print(out["output"])
