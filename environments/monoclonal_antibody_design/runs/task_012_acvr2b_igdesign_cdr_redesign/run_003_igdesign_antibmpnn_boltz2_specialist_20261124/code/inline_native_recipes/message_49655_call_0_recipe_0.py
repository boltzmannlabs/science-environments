import json
p='plan_run001_v1.json'
plan=json.load(open(p))
fix={'WFA_gen':'SN0_integrity','WFB_gen':'SN0_integrity','WFC_gen':'SN0_integrity','WFD_gen':'SN0_integrity','EVAL_cells':'SN0_integrity','STRUCT_boltz2':'SN0_integrity','REPORT_bundle':'SN0_integrity'}
for s in plan['stages']:
    if s['id'] in fix and fix[s['id']] not in s['depends_on']:
        s['depends_on'].append(fix[s['id']])
json.dump(plan,open(p,'w'),indent=1)
print('fixed depends_on')
