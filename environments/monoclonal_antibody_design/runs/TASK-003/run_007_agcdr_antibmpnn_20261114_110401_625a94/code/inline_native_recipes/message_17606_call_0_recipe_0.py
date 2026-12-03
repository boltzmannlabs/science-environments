import json, csv
sel = json.load(open('runs/run_001/candidates/screening_selection.json'))['selected']
panel = json.load(open('inputs/pd1_panel_published.json'))['panel']
h965 = panel['Anti-PD1-H965']
rows = [{'seq_id': 'H965_control', 'Heavy_chain': h965['VH'], 'Light_chain': h965['VL']}]
for c in sel:
    rows.append({'seq_id': f"cand_rank{c['selection_rank']}", 'Heavy_chain': c['VH'], 'Light_chain': c['VL']})
with open('inputs/properties_input.csv','w',newline='') as f:
    w = csv.DictWriter(f, fieldnames=['seq_id','Heavy_chain','Light_chain'])
    w.writeheader(); w.writerows(rows)
print('rewritten with seq_id column;', len(rows), 'rows')
