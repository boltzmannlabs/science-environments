"""Validate static PROPKA groups against retained disulfide connectivity."""
from pathlib import Path
import csv,json,hashlib
from openmm.app import PDBFile
B=Path('.');O=B/'results/TASK-001/run_002_nonmd';C=B/'config/tasks/TASK-001/run_002_nonmd'
source=B/'runs/TASK-001/run_001_final/inputs/processed/prepared/clash_rollback/W1_clash_rollback.pdb';p=PDBFile(str(source));ss=set()
for a,b in p.topology.bonds():
 if a.name==b.name=='SG':ss.update([(a.residue.chain.id,int(a.residue.id)),(b.residue.chain.id,int(b.residue.id))])
raw=list(csv.DictReader((O/'static_protonation_estimates.csv').open()));valid=[];excluded=[]
for x in raw:
 key=(x['chain'],int(x['coordinate_residue_number']))
 if x['residue']=='CYS' and key in ss:
  excluded.append({**x,'reason':'Disulfide-bonded cysteine; raw PROPKA high-pKa sentinel is not a physical titration estimate. Do not interpret its Henderson-Hasselbalch fraction.'})
 else:valid.append(x)
for name,rows in [('static_protonation_estimates_validated.csv',valid),('static_disulfide_exclusions.csv',excluded),('introduced_histidine_static_predictions.csv',[x for x in valid if x['introduced_histidine']=='True'])]:
 with (O/name).open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
stages=[{'stage':1,'requirement':'Verified W1 sequence and residue/atom maps','nonmd_result':'Reused existing verified inputs/maps without changing sequence','MD_dependent_remainder':'None in identity stage'}, {'stage':2,'requirement':'Matched physical preparation','nonmd_result':'Reused existing prepared CpH systems and static QC; no completed preparation restarted','MD_dependent_remainder':'Production coupling/physical-model qualification remains unresolved'}, {'stage':3,'requirement':'Minimization and NVT/NPT preparation','nonmd_result':'Existing accepted 4 ns preparation retained and analyzed; no new dynamics','MD_dependent_remainder':'No new equilibration authorized in the non-MD pass'}, {'stage':4,'requirement':'Coupled CpH/GaMD sampling','nonmd_result':'No substitute production or fabricated ensemble','MD_dependent_remainder':'All mandatory enhanced sampling withheld by user'}, {'stage':5,'requirement':'Per-frame coordinates','nonmd_result':'Calculated summaries, blocks and descriptive pH contrasts from existing preparation-only coordinate CSV','MD_dependent_remainder':'Production coordinate ensembles unavailable'}, {'stage':6,'requirement':'Relative conformational PMF','nonmd_result':'Not calculated from restrained preparation or static models','MD_dependent_remainder':'Requires validated production bias/protonation records and reweighting'}, {'stage':7,'requirement':'Conventional comparison trajectories','nonmd_result':'No fabricated conventional summaries','MD_dependent_remainder':'Required comparison trajectories withheld by user'}, {'stage':8,'requirement':'Numerical outputs and uncertainty','nonmd_result':'Non-MD CSVs/reports and conditional block/ACF diagnostics exported; static PROPKA is separately labeled','MD_dependent_remainder':'Production basin populations, PMFs and independent-run uncertainty remain unavailable'}]
with (O/'stage_inventory.csv').open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=list(stages[0]));w.writeheader();w.writerows(stages)
result={'raw_PROPKA_condition_rows':len(raw),'validated_titratable_condition_rows':len(valid),'disulfide_sentinel_condition_rows_excluded':len(excluded),'raw_group_count':len(raw)//2,'validated_group_count':len(valid)//2,'disulfide_groups':len(ss),'introduced_histidine_rows':sum(x['introduced_histidine']=='True' for x in valid),'new_MD_steps':0,'note':'Original raw output remains untouched; use the validated table for interpretation. No original PMF, affinity or dynamic endpoint is substituted.'}
(C/'static_protonation_validation.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
