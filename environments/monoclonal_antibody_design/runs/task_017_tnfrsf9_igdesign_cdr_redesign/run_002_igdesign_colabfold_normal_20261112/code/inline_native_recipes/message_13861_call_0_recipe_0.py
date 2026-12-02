from sci_tools import terminal
url = "https://storage.googleapis.com/boltbio-bz/users/68d12a5de5b6a2fdc0e3c443/Multimer_Structure_Prediction/colabfold_multimer/6af6bacbd9fa23e54d2e4061/output.zip?X-Goog-Algorithm=GOOG4-RSA-SHA256&X-Goog-Credential=azurevms%40boltchem-general-324210.iam.gserviceaccount.com%2F20261113%2Fauto%2Fstorage%2Fgoog4_request&X-Goog-Date=20261113T075141Z&X-Goog-Expires=300&X-Goog-SignedHeaders=host&response-content-disposition=inline&X-Goog-Signature=0b1ef250f3dde76ec97e5b54f436d468731c50cc8c150d1df666936079b417f952721705a3b3973457555ab791406523fb9d030f333b67f45bd38d70b6b62d015b6c5827eed209a7ff525d0f25fa39c3ae2e08099eb8655dd39817b5d3d818d3f7aa36b6b51c650a4e8b22d27161374367a76cbce8b2c3412b0090625a2e19b694bfff70993808adff7bf0f695a444965d3c5f31febd7bdb239003aa1f85db9c37c9c8f162f26eb06b7b508043649ba9142955bf980ab99521ce518c03ead71bc435ba7225cd3079f6965ddea438c090f913a1d22270d9a240521e720f95a00e67b406e0244e99ef8e286c23f747d2580bd49d115eb67fc7eca70d20a0b1fa76"
out = terminal(
 f'curl -s -m 240 -w "HTTP %{{http_code}} size %{{size_download}}\\n" -o /home/boltzmann10/.sci/workspace/outputs/hcdr3_only_rank2.zip "{url}" && '
 'cd /home/boltzmann10/.sci/workspace/outputs && unzip -o -q hcdr3_only_rank2.zip -d hcdr3_only_rank2 && '
 'find hcdr3_only_rank2 -name "*_unrelaxed_rank_001_*.pdb" | wc -l && rm -f hcdr3_only_rank2.zip', timeout=300)
print(out["output"])
