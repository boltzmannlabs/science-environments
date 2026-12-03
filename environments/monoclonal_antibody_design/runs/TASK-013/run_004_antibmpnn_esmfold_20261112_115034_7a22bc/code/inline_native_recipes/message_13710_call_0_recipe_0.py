import json
d = json.load(open('/home/boltzmann10/.sci/workspace/outputs/candidates_processed.json'))
REF_VL = "DIQMTQSPSSLSASVGDRVTITCGASENIYGALNWYQQKPGKAPKLLIYGATNLADGVPSRFSGSGSGTDFTLTISSLQPEDFATYYCQNVLNTPLTFGQGTKVEIK"
sel = json.load(open('/home/boltzmann10/.sci/workspace/outputs/structure_selection.json'))
ids = {'h3only_s087':87,'h3only_s063':63,'h3only_s005':5,'h123_s085':85,'h123_s007':7,'h123_s015':15}
for key in ids:
    src = d['h3'] if key.startswith('h3only') else d['h123']
    r = next(x for x in src if x['sample']==ids[key])
    assert r['vl'] == REF_VL
    print(f"{key}|{r['vh']}")