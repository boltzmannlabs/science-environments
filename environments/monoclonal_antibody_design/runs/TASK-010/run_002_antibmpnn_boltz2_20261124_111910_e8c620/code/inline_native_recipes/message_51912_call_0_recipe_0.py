# parse_PDB_biounits reads ALL ATOM CA lines without dedup -> altloc/duplicate entries inflate length.
# 215 vs 199: 16 extra CA lines. Check duplicates:
from collections import Counter
import re
c=Counter()
alt=Counter()
for line in open('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/inputs_external/chimera_data/structures/2q8b.pdb'):
    if line.startswith('ATOM') and line[12:16].strip()=='CA' and line[21]=='H':
        c[(int(line[22:26]),line[26].strip())]+=1
        alt[line[16]]+=1
dups={k:v for k,v in c.items() if v>1}
print('dup resnums:', len(dups), 'altloc chars:', dict(alt))
print(list(dups.items())[:8])
