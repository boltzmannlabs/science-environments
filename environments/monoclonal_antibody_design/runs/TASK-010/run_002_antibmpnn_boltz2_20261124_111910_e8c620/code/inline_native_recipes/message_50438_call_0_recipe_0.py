import json, copy
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design'
plan=json.load(open(R+'/.execution/plan_v1.json'))
w1=[s for s in plan['stages'] if s['id']=='W1_S1_diffab_design'][0]
new=copy.deepcopy(w1)
new['id']='W1_S1_diffab_design_v2'
new['outputs']=[
 {"path":"runs_w1_v2/diffab_design_manifest.json","role":"designed_pdbs_manifest"},
 {"path":"runs_w1_v2/design_receipt.json","role":"receipt"}]
new.setdefault('parameters',{})
new['parameters']['capacity_note']='v2: gpu_mb 8192->4096, batch 8->1 (identical K=1/seed-42 sampling; batch affects only sampler batching); outputs moved to runs_w1_v2 for distinct versioned paths'
new['resources']={"cpu":8,"ram_mb":8192,"gpu":True,"gpu_mb":4096}
new['command']=['/bin/bash','code/W1_S1_diffab_design.sh']
new['cwd']='.'
json.dump(new, open(R+'/.execution/w1s1_replacement.json','w'), indent=2)
# also update the driver script to write into runs_w1_v2
import re
p=R+'/code/W1_S1_diffab_design.sh'
s=open(p).read()
s=s.replace('OUT="$ROOT/runs_w1/diffab_design"','OUT="$ROOT/runs_w1_v2/diffab_design"')
s=s.replace('runs_w1/design_receipt.json','runs_w1_v2/design_receipt.json')
s=s.replace("runs_w1/driver.log","runs_w1_v2/driver.log")
s=s.replace("runs_w1/diffab_design_manifest.json","runs_w1_v2/diffab_design_manifest.json")
s=s.replace("os.path.join(ROOT, 'runs_w1/diffab_design')","os.path.join(ROOT, 'runs_w1_v2/diffab_design')")
s=s.replace("-b', '1'","-b', '1'")  # already batch 1
open(p,'w').write(s)
print('v2 staged; outputs:', [o['path'] for o in new['outputs']])