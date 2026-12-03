from pathlib import Path
p=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/tasks/monoclonal_antibody_design/monoclonal.md')
text=p.read_text()
for key in ['##','Boltz2','Benchmark','report','workflow','structure','antibody']:
 print(key, text.lower().find(key.lower()))
print('lines',len(text.splitlines()),'chars',len(text))
print('\n'.join(f'{i+1}: {line}' for i,line in enumerate(text.splitlines()) if any(k in line.lower() for k in ['boltz2','benchmark','workflow','structure','report'])[:80]))