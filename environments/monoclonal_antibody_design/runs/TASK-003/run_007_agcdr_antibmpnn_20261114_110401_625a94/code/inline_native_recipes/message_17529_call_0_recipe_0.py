import csv, json
from collections import Counter
rows = list(csv.DictReader(open('antibmpnn_results.csv')))
print('rows:', len(rows))
print('columns:', list(rows[0].keys()))
# group by pdb
by_pdb = Counter(r['pdb_name'] for r in rows)
print('pdbs:', len(by_pdb), '| per pdb:', set(by_pdb.values()))
# Cys check on CDR positions (same masks)
INP='/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_003_pd1_framework_guided_cdr_design/inputs'
panel = json.load(open(f'{INP}/pd1_panel_published.json'))['panel']
h965 = panel['Anti-PD1-H965']
cys = 0; novel = 0; passall = 0
FR = json.load(open(f'{INP}/framework_table1.json'))['FR_blocks']
published = {tuple(sorted(p['CDRs'].items())) for p in panel.values()}
for r in rows:
    vh, vl = r['heavy_chain'].strip(), r['light_chain'].strip()
    if len(vh)!=117 or len(vl)!=108: continue
    cdrs = {'H1': vh[25:32], 'H2': vh[51:57], 'H3': vh[98:106], 'L1': vl[23:34], 'L2': vl[49:56], 'L3': vl[88:98]}
    ok_fr = (vh[:25]==FR['FR-H1'] and vh[32:35]=='AMS' and vh[35:51]=='WVRQAPGKGLEWVSAI' and vh[57:98]==FR['FR-H3'] and vh[106:]==FR['FR-H4'] and vl[:23]==FR['FR-L1'] and vl[34:49]==FR['FR-L2'] and vl[56:88]==FR['FR-L3'] and vl[98:]==FR['FR-L4'])
    has_cys = any('C' in v for v in cdrs.values())
    is_pub = tuple(sorted(cdrs.items())) in published
    if has_cys: cys += 1
    if not is_pub: novel += 1
    if ok_fr and not has_cys and not is_pub: passall += 1
print(f'Cys-in-CDR rows: {cys}/{len(rows)} | novel: {novel} | pass all gates: {passall}')
