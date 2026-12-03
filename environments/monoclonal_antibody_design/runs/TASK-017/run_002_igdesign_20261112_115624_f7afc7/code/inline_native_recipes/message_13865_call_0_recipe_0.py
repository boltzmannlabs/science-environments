from sci_tools import terminal
url = "https://storage.googleapis.com/boltbio-bz/users/68d12a5de5b6a2fdc0e3c443/Multimer_Structure_Prediction/colabfold_multimer/6af6bae69a6c9ab9e9fe48e1/output.zip?X-Goog-Algorithm=GOOG4-RSA-SHA256&X-Goog-Credential=azurevms%40boltchem-general-324210.iam.gserviceaccount.com%2F20261113%2Fauto%2Fstorage%2Fgoog4_request&X-Goog-Date=20261113T075208Z&X-Goog-Expires=300&X-Goog-SignedHeaders=host&response-content-disposition=inline&X-Goog-Signature=6dff273910f4a2d7dff15a4b9d7451fa75a10219aee1d91784f5886bfb7af3a2238eb3b69a75cd95e9bb79c0c502b4777dbcad982e359c1873a93577c1b3e25116b0e8a25240b457e3243f3ad5a0ef28b157240c2f1e0b4a5ee45fe03a55cb9c0135fe53e9951821823f9d282abcd6e7ceda6e64f7311a4709282e648064cfd70740147fa03d0e2c962b0e2ff9068a918bf63300df4308ba942a5409f172f2c25133c08f964b0040c373ca68357e6b0c361cf0082947d89087eebce2a30c154a47ca915602a3fddab0214d2e1ac2926e92750537758a1f9183eeab5f7031c8799e6a8767f42466068bd6c1c8ab73b2f95c74f5b0293ba6ff7b7fc0783c018028"
out = terminal(
 f'curl -s -m 240 -w "HTTP %{{http_code}} size %{{size_download}}\\n" -o /tmp/r3.zip "{url}" && '
 'cd /home/boltzmann10/.sci/workspace/outputs && unzip -o -q /tmp/r3.zip -d hcdr3_only_rank3 && '
 'find hcdr3_only_rank3 -name "*_unrelaxed_rank_001_*.pdb" | wc -l && rm -f /tmp/r3.zip', timeout=300)
print(out["output"])
