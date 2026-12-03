from pathlib import Path
import csv,json
base=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design')
r=base/'results/task_004_lcat_reference_fab_cdrh3_reconstruction/20261111_lcat_cdrh3_multworkflow';dq=json.loads((r/'evidence/dockq_task004.json').read_text());by={Path(x['model']).stem.replace('_complex',''):x for x in dq['results']}
# Add DockQ fields to the normalized candidate inventory.
with (r/'candidates.csv').open(newline='') as f:rows=list(csv.DictReader(f))
fields=list(rows[0])
for k in ['DockQ','Fnat','iRMS_A','LRMS_A','Fnonnat']:
 if k not in fields:fields.append(k)
for row in rows:
 key=row['candidate_id']
 if key in by:
  x=by[key];row.update({'DockQ':f"{x['dockq']:.3f}",'Fnat':f"{x['fnat']:.3f}",'iRMS_A':f"{x['irms']:.3f}",'LRMS_A':f"{x['lrms']:.3f}",'Fnonnat':f"{x['fnonnat']:.3f}"})
with (r/'candidates.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(rows)
# Add structured DockQ results to metrics.
mp=r/'metrics.json';m=json.loads(mp.read_text());m['open_source_dockq']={'tool':dq['tool'],'tool_path':dq['tool_path'],'tool_sha256':dq['tool_sha256'],'biopython_runtime':dq['biopython_runtime'],'protocol':dq['protocol'],'results':dq['results'],'comparison_note':'Candidate-level full-complex DockQ is newly computed; it is not identical to the AbFlow Table 1/2 aggregate evaluation scope.'};m['comparison']=m.get('comparison','').replace('DockQ unavailable','DockQ newly computed with retained AbFlow DockQ implementation')
mp.write_text(json.dumps(m,indent=2)+'\n')
# Update benchmark CSV rows.
p=r/'benchmark_comparison.csv';
with p.open(newline='') as f:br=list(csv.DictReader(f))
for row in br:
 if row['metric']=='DockQ':
  row['executed_value']='sample1=0.539; sample6=0.506; sample9=0.537';row['comparability']='partial_not_directly_comparable';row['scope']='full predicted antibody-antigen complex vs deposited 5BV7';row['source_or_evidence']='evidence/dockq_task004.json';
  row['unit_or_scale']='DockQ 0-1';
  row['published_value']='0.423 ± 0.161 (Table 1); 0.431 (Table 2)';
for row in br:
 if row['metric']=='Boltz2 structure-predicted candidates': row['executed_value']='3 (DockQ evaluated)'
with p.open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(br[0]));w.writeheader();w.writerows(br)
# Append a transparent report section.
rep=r/'report.md';txt=rep.read_text();section='''\n\n## Additional reproduced metric: DockQ\n\nThe retained AbFlow DockQ implementation was run on the three Boltz2 complexes against deposited 5BV7, using model antibody chains B/C versus antigen chain A, the same chain mapping as the task record. Runtime: Biopython 1.88; DockQ source SHA-256 is recorded in `evidence/dockq_task004.json`.\n\n| Candidate | DockQ | Fnat | iRMS (Å) | LRMS (Å) |\n|---|---:|---:|---:|---:|\n| task004_sample1 | 0.539 | 0.745 | 1.427 | 11.647 |\n| task004_sample6 | 0.506 | 0.800 | 1.473 | 16.516 |\n| task004_sample9 | 0.537 | 0.764 | 1.203 | 15.219 |\n\nThese scores exceed the AbFlow Table 1 mean DockQ (0.423) and Table 2 full-atom DockQ (0.431) numerically, but the comparison is not like-for-like: the published values are aggregate evaluations, while these are three single-case predicted-complex scores with a deposited reference and a different evaluation scope. They are not evidence of dataset-level improvement.\n'''
if '## Additional reproduced metric: DockQ' not in txt: rep.write_text(txt+section)
print('updated task004 DockQ',[(k,round(v['dockq'],3)) for k,v in by.items()])