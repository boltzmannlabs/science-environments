from pathlib import Path
base=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design')
patterns=['745','SAbDab','DesignAb','RAbD','Mut1','DockQ','IS <= 0.2','interface similarity']
for pat in patterns:
 print('\nPATTERN',pat)
 hits=[]
 for root in [base/'benchmark',base/'results',base/'src']:
  for p in root.rglob('*'):
   if p.is_file() and p.suffix in {'.md','.csv','.json','.fa','.fasta','.pdb','.yaml','.yml','.txt'}:
    try:t=p.read_text(errors='ignore')
    except:continue
    if pat.lower() in t.lower():hits.append(str(p.relative_to(base)))
 print('\n'.join(hits[:80]), 'count=',len(hits))