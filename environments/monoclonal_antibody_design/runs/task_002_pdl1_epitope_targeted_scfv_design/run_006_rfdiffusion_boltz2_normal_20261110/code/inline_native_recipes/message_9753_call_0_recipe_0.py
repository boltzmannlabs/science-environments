from Bio.PDB import PDBParser
from pathlib import Path
import numpy as np, json
base=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_003_pd1_framework_guided_cdr_design/20261110_local_proteinmpnn_boltz2')
res={}
for cid in ['task003_cand11','task003_cand9','task003_cand2']:
 p=base/'structures'/f'{cid}_complex.pdb'; s=PDBParser(QUIET=True).get_structure(cid,p)[0]
 vh=s['A']; pd1=s['C']
 vh_res=[r for r in vh if r.id[0]==' ']; cdr=[r for r in vh_res if 97<=r.id[1]<=106]
 pd_atoms=[a for r in pd1 if r.id[0]==' ' for a in r.get_atoms() if a.element!='H']
 contact_pairs=set(); pd_res=set(); minD=1e9
 for r in cdr:
  for a in r.get_atoms():
   if a.element=='H': continue
   for b in pd_atoms:
    d=float(np.linalg.norm(np.asarray(a.coord)-np.asarray(b.coord)))
    minD=min(minD,d)
    if d<5.0: contact_pairs.add((r.id[1],b.get_parent().id[1])); pd_res.add(b.get_parent().id[1])
 res[cid]={'cdrh3_residue_range':'VH 97-106','cdrh3_pd1_contact_pairs_lt5A':len(contact_pairs),'cdrh3_pd1_contacting_residues':sorted(pd_res),'cdrh3_min_distance_A':round(minD,3)}
print(json.dumps(res,indent=2))
out=base/'evidence/open_source_epitope_contacts.json'; out.write_text(json.dumps({'tool':'Biopython 1.85 + numpy 1.26.4','cutoff_A':5.0,'chain_mapping':'VH=A, VL=B, PD1=C','results':res},indent=2)+'\n')
