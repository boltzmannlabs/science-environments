import json, copy
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design'
plan=json.load(open(R+'/.execution/plan_v1.json'))
w=[s for s in plan['stages'] if s['id']=='W1_S2_convert_validate'][0]
new=copy.deepcopy(w)
new['id']='W1_S2_convert_validate_v2'
new['kind']='manual'
new['outputs']=[
 {"path":"runs_w1_v2/predictions/manifest.json","role":"pred_manifest"},
 {"path":"runs_w1_v2/convert_report.json","role":"report"}]
new.setdefault('parameters',{})['execution_note']='v2 manual record: script code/W1_S2_convert.py executed by MAIN (struct-filter env); parses designed PDBs, framework-Kabsch into native frame, writes P4-validated .pt contract'
json.dump(new, open(R+'/.execution/w1s2_replacement.json','w'), indent=2)
print('ok')