from pathlib import Path
import csv,json
base=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design')
r=base/'results/task_003_pd1_framework_guided_cdr_design/20261110_local_proteinmpnn_boltz2'
rows=[]
for x in csv.DictReader((r/'candidates.csv').open()):
 seq=x.get('generated_cdrh3',''); native='AKEYINTFTY'
 if not seq: continue
 matches=sum(a==b for a,b in zip(seq,native)); length=min(len(seq),len(native)); aar=matches/length if length else None
 rows.append({'candidate_id':x['candidate_id'],'cdrh3_sequence':seq,'native_cdrh3':native,'length':len(seq),'matches_over_10':matches,'AAR':round(aar,4),'selection_status':x.get('selection_status',''),'structure_file':x.get('structure_file','')})
out={'tool':'Python standard library sequence comparison (reproducible exact identity calculation)','definition':'AAR = exact position matches between generated H965 CDR-H3 and native AKEYINTFTY over 10 positions','native_cdrh3':'AKEYINTFTY','results':rows,'shortlist':[x for x in rows if x['selection_status']=='shortlisted']}
(r/'evidence/task003_candidate_aar.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out['shortlist'],indent=2))