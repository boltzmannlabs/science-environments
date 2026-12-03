from pathlib import Path
import re,csv,json
p=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/src/task_002_pdl1_epitope_targeted_scfv_design/runs/20261113_boltzmann_only/inputs/panel/designed_sequences.fasta')
records={}
name=None
for line in p.read_text().splitlines():
 if line.startswith('>'):
  name=line[1:].split()[0]; records[name]=''
 else: records[name]+=line.strip()
for k,s in records.items():
 m=re.search(r'(GGGGSGGGGSGGGGS)',s)
 print(k,len(s),m.start() if m else None,m.group(1) if m else None)
 if m: print('VH',len(s[:m.start()]),'VL',len(s[m.end():]))
