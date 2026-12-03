from sci_tools import terminal
url = "https://storage.googleapis.com/boltbio-bz/users/68d12a5de5b6a2fdc0e3c443/Multimer_Structure_Prediction/colabfold_multimer/6af6bb8e151859e2f5a9ef0d/output.zip?X-Goog-Algorithm=GOOG4-RSA-SHA256&X-Goog-Credential=azurevms%40boltchem-general-324210.iam.gserviceaccount.com%2F20261113%2Fauto%2Fstorage%2Fgoog4_request&X-Goog-Date=20261113T193139Z&X-Goog-Expires=300&X-Goog-SignedHeaders=host&response-content-disposition=inline&X-Goog-Signature=5c3cd98feaca59acfd0edf330ead41d1f614038ed4027dc8907343eb569333e0a40a597c8181b269752bb46f91d3f3d0beaac6aabdfbcba3a4662b3cc080c0bf34d63b3245c296bcb32a05f230766c99f8af3119d2fc58b2dafc0c22672c5b8ff08837a70670567b193c12c05231a6b6d1c08f41e50c192d2890d330a09b435098d360ccc6da0a5569c756c04dda06e983f514f762657d37dbc05a80396d5bcf47a2222c18cd3ec9d775cfe6b3e8808c5177ae8c1ace6e90b3042e4e62fb986776299eb931a628da87cf07e4d0b9eeabc97b977390832ebeac68375a0e244e2e662708730fa1871eff8ef96ce483a3d1352a1b92b073fccf0d50bee653035f86"
out = terminal(
 f'curl -s -m 240 -w "HTTP %{{http_code}} size %{{size_download}}\\n" -o /tmp/h25.zip "{url}" && '
 'cd /home/boltzmann10/.sci/workspace/outputs && unzip -o -q /tmp/h25.zip -d hcdr123_rank25; '
 'echo "rank1: $(find hcdr123_rank25 -name \'*_unrelaxed_rank_001_*.pdb\' | wc -l)"; rm -f /tmp/h25.zip; '
 'echo "=== inventory ==="; for d in reference_utomilumab hcdr3_only_rank{1,2,3,4,5} hcdr123_rank{21,22,23,24,25}; do echo "$d: $(find $d -name \'*_unrelaxed_rank_001_*.pdb\' | wc -l)"; done', timeout=300)
print(out["output"])
