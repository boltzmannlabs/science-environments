import json
base = '/home/boltzmann10/.sci/workspace/outputs'
sel = json.load(open(f'{base}/structure_selection.json'))
REF_VH = "QVQLVQSGAEVKKPGASVKVSCKASGYIFSNYWIQWVRQAPGQGLEWMGEILPGSGSTEYTENFKDRVTMTRDTSTSTVYMELSSLRSEDTAVYYCARYFFGSSPNWYFDVWGQGTLVTVSS"
REF_VL = "DIQMTQSPSSLSASVGDRVTITCGASENIYGALNWYQQKPGKAPKLLIYGATNLADGVPSRFSGSGSGTDFTLTISSLQPEDFATYYCQNVLNTPLTFGQGTKVEIK"
assert sel['reference']['vh'] != REF_VH, "was a designed sample"
sel['reference'] = {'vh': REF_VH, 'vl': REF_VL, 'note': 'native 5I5K Fv (VH 120aa + VL 107aa)'}
json.dump(sel, open(f'{base}/structure_selection.json','w'), indent=1)
print("Reference fixed:", sel['reference']['note'])
print("VH len", len(REF_VH), "VL len", len(REF_VL))
# job list
jobs = [('ref', REF_VH, REF_VL)]
for r in sel['top_h3']:
    jobs.append((f"h3only_s{r['sample']:03d}", r['vh'], r['vl']))
for r in sel['top_h123']:
    jobs.append((f"h123_s{r['sample']:03d}", r['vh'], r['vl']))
json.dump(jobs, open(f'{base}/boltz2_jobs.json','w'), indent=1)
for name, vh, vl in jobs: print(name, len(vh), len(vl))
