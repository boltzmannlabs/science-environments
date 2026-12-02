from sci_tools import terminal
url = "https://storage.googleapis.com/boltbio-bz/users/68d12a5de5b6a2fdc0e3c443/Multimer_Structure_Prediction/colabfold_multimer/6af6bb5d9a6c9ab9e9fe4948/output.zip?X-Goog-Algorithm=GOOG4-RSA-SHA256&X-Goog-Credential=azurevms%40boltchem-general-324210.iam.gserviceaccount.com%2F20261113%2Fauto%2Fstorage%2Fgoog4_request&X-Goog-Date=20261113T193041Z&X-Goog-Expires=300&X-Goog-SignedHeaders=host&response-content-disposition=inline&X-Goog-Signature=2e6680cc20a3e52d856b2896990993c6e3befb5475665afe0d0e4173db51737c80078f4f130e4e850cdfdf2c6c14362357adeba9cba9e2bd559cba116ac7794b988cd423064305b35ba6f012cf5a4609466e35f7930a0049d2bc3662bc38e8ab353021e42e27036c371c517b353a00a5070ed2393b7f561b06623846e4ff3f93ca60c59b41e2a0aaee7edcea5d8955df28b6edfe44df7eda0eb6c5fb576052051b72fdb1bf8c46324df9d50d1221d041b5e202f1fd258fe20da67c89798c5399cb13b387765e1cf2a1a6d8775468b6f6e11aaa13ff756ff680b4c8000b6ec1c40fa0409d28a72d18e9a39888c9ea8229445c7efba6244fb55a6f498f015e1866"
out = terminal(
 f'curl -s -m 240 -w "HTTP %{{http_code}} size %{{size_download}}\\n" -o /tmp/h22.zip "{url}" && '
 'cd /home/boltzmann10/.sci/workspace/outputs && unzip -o -q /tmp/h22.zip -d hcdr123_rank22; '
 'echo "rank1: $(find hcdr123_rank22 -name \'*_unrelaxed_rank_001_*.pdb\' | wc -l)"; rm -f /tmp/h22.zip', timeout=300)
print(out["output"])
