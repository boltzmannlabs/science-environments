import csv, json
INP='inputs'
FR = json.load(open(f'{INP}/framework_table1.json'))['FR_blocks']
panel = json.load(open(f'{INP}/pd1_panel_published.json'))['panel']
h965 = panel['Anti-PD1-H965']
rows = list(csv.DictReader(open('/home/boltzmann10/.sci/workspace/outputs/antibmpnn/antibmpnn_results.csv')))
vh = rows[0]['heavy_chain'].strip(); vl = rows[0]['light_chain'].strip()
ref_vh, ref_vl = h965['VH'], h965['VL']
for ch, ref, seq in (('H', ref_vh, vh), ('L', ref_vl, vl)):
    diffs = [(p+1, ref[p], seq[p]) for p in range(min(len(ref),len(seq))) if ref[p]!=seq[p]]
    print(ch, 'len', len(seq), 'vs ref', len(ref), 'diffs:', diffs[:30])
