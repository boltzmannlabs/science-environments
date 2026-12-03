import json,urllib.request
x=json.load(urllib.request.urlopen('https://zenodo.org/api/records/12602915',timeout=120))
for f in x['files']:
 if f['key'] in ['esm_ppi_650m_ab.pth','alphafold_4_ptm.pth','tfold_ag_base.pth','tfold_ag_ppi.pth']:
  print(f['key'],f['checksum'],f['size'])