# check bfactor distribution in the failed sample vs a good HA sample
from Bio.PDB import PDBParser
from collections import Counter
p=PDBParser(QUIET=True)
for f,tag in [("/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design/run_001_ppiflow_antibmpnn_boltz2/wfA/generation/RSV_A/nanobody_rsva_0.pdb","rsva"),
              ("/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design/run_001_ppiflow_antibmpnn_boltz2/wfA/generation/HA/nanobody_ha_0.pdb","ha0")]:
    s=p.get_structure("s",f)
    c=Counter()
    for r in s[0]['A']:
        bf=tuple(sorted({round(a.bfactor,2) for a in r}))
        c[bf]+=1
    print(tag, dict(list(c.items())[:6]))
