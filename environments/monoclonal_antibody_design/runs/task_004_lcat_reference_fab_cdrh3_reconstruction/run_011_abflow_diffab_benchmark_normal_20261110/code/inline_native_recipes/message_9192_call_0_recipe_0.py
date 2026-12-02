from pathlib import Path
import csv,json
base=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design')
r=base/'results/task_004_lcat_reference_fab_cdrh3_reconstruction/20261111_lcat_cdrh3_multworkflow'
def read(p):
 with p.open(newline='') as f:return list(csv.DictReader(f))
def write(p,rows,fields):
 with p.open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=fields,extrasaction='ignore');w.writeheader();w.writerows(rows)
cur=read(r/'candidates.csv');by={x['candidate_id']:x for x in cur};fields=list(cur[0])
for k in ['generation_status','generated_source','sample','pmnn_score','cdrh3_sequence']:
 if k not in fields:fields.append(k)
rows=[];seen=set()
# Preserve current ordering and selected/control identities.
for x in cur:
 rows.append(x);seen.add(x['candidate_id'])
# Add complete CDR_Generator population from retained developability metrics.
dev=json.loads((r/'evidence/developability_cdr_gen.json').read_text())
for cid,met in dev.items():
 if cid=='native':continue
 if cid in seen:continue
 z={k:'' for k in fields};z.update({'candidate_id':cid,'workflow':'CDR_Generator/EvoDiff (Boltzmann)','generation_status':'generated_not_evaluated','generated_source':'evidence/developability_cdr_gen.json','cdrh3_sequence':'','selection_status':'generated_not_evaluated','selection_reason':'Generated CDR_Generator/EvoDiff candidate; no structure evaluation retained.'})
 rows.append(z);seen.add(cid)
# Add complete AntiBMPNN population from retained AAR JSON.
anti=json.loads((r/'evidence/antibmpnn_aar.json').read_text())
for x in anti:
 cid='agcdr_'+str(x['id'])
 if cid in seen:continue
 z={k:'' for k in fields};z.update({'candidate_id':cid,'workflow':'AgCDR-Diff+AntiBMPNN (Boltzmann)','generation_status':'generated_not_evaluated','generated_source':'evidence/antibmpnn_aar.json','cdrh3_sequence':x.get('cdrh3',''),'selection_status':'generated_not_evaluated','selection_reason':'Generated AgCDR-Diff/AntiBMPNN candidate; no candidate-level structure evaluation retained.','AAR':x.get('aar',''),'structure_file':x.get('pdb','') if False else ''})
 rows.append(z);seen.add(cid)
write(r/'candidates.csv',rows,fields)
print('task004_complete_inventory_rows=',len(rows),'unique=',len(seen),'cdr_generator_added=',len(dev)-1,'agcdr_added=',len(anti))