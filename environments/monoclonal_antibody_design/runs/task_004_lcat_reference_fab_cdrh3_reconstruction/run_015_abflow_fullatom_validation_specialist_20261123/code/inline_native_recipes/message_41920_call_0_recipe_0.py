# anchor geometry for the gly bridge
import math
p='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/runs/s1_adapter/antibody_HL_masked.pdb'
ca={}
for l in open(p):
    if l.startswith('ATOM') and l[21]=='C' and l[12:16].strip()=='CA':
        ca[l[22:27].strip()]=(float(l[30:38]),float(l[38:46]),float(l[46:54]))
a,b=ca['104'],ca['118']
print('C104 CA',a); print('C118 CA',b)
print('anchor distance: %.2f A'%math.dist(a,b))
print('contour needed: 18 bonds x 3.8 = 68.4 A')
