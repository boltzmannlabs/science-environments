from sci_tools import terminal
url = "https://storage.googleapis.com/boltbio-bz/users/68d12a5de5b6a2fdc0e3c443/Multimer_Structure_Prediction/colabfold_multimer/6af6bb0b9a6c9ab9e9fe4928/output.zip?X-Goog-Algorithm=GOOG4-RSA-SHA256&X-Goog-Credential=azurevms%40boltchem-general-324210.iam.gserviceaccount.com%2F20261113%2Fauto%2Fstorage%2Fgoog4_request&X-Goog-Date=20261113T075237Z&X-Goog-Expires=300&X-Goog-SignedHeaders=host&response-content-disposition=inline&X-Goog-Signature=23c7a638399b2df574e6f5854cdb4f47e93d1fe89bd66993da0d741586b2995741dfaf83929fadd82fe3eed5e747449408df073d48e087f808a1d9c517eff425752f61c06f54b5f5b6a12063cb25e152a78a56f49c804c07c539e4a8ed54ee0410d143984891240e11ba7f9adc0c80b66da3140908d09049cd88083538fd00c026f4c1d15417f809e7e998d89538f9349db5b05f2746996243ae23b7799c782552f49432d0a4281048758b34537467560b7e32e07b8f96a7edcd75dde85edace56ca720c3c92c62aafd12063a5afb55db33c3a9b8664283228ad429e0ff24f0bb266d7e082f9b6dd4a6ef88064a559a6a5378e7ee09a6095f67664e3f946bc0f"
out = terminal(
 f'curl -s -m 240 -w "HTTP %{{http_code}} size %{{size_download}}\\n" -o /tmp/r4.zip "{url}" && '
 'cd /home/boltzmann10/.sci/workspace/outputs && unzip -o -q /tmp/r4.zip -d hcdr3_only_rank4 && '
 'find hcdr3_only_rank4 -name "*_unrelaxed_rank_001_*.pdb" | wc -l && rm -f /tmp/r4.zip', timeout=300)
print(out["output"])
