from pathlib import Path
import csv,json
base=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design');r=base/'results/task_004_lcat_reference_fab_cdrh3_reconstruction/20261111_lcat_cdrh3_multworkflow'
rms=json.loads((r/'evidence/current_candidates_abflow_cdrh3_rmsd.json').read_text())['results'];rm={x['candidate_id']:x for x in rms}
with (r/'candidates.csv').open(newline='') as f:rows=list(csv.DictReader(f))
fields=list(rows[0])
for k in ['AbFlow_CDRH3_RMSD_raw','AbFlow_CDRH3_RMSD_Kabsch']:
 if k not in fields:fields.append(k)
for row in rows:
 if row['candidate_id'] in rm:
  row['AbFlow_CDRH3_RMSD_raw']=f"{rm[row['candidate_id']]['AbFlow_CDRH3_RMSD_raw']:.3f}";row['AbFlow_CDRH3_RMSD_Kabsch']=f"{rm[row['candidate_id']]['AbFlow_CDRH3_RMSD_Kabsch']:.3f}"
with (r/'candidates.csv').open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(rows)
# Update benchmark row.
p=r/'benchmark_comparison.csv'
with p.open(newline='') as f:rows=list(csv.DictReader(f));fields=list(rows[0])
for row in rows:
 if row['record_type']=='current_task004' and row['metric']=='CDR-H3 RMSD':
  row['executed_value']='AbFlow raw=33.095–39.858 Å; Kabsch=3.205–3.336 Å';row['scope']='19-residue CDR-H3 C-alpha; same AbFlow compute_rmsd implementation';row['comparability']='below_reproduced_baseline';row['source_or_evidence']='evidence/current_candidates_abflow_cdrh3_rmsd.json'
with p.open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(rows)
# Update metrics.
mp=r/'metrics.json';m=json.loads(mp.read_text());m['current_candidate_method_matched_metrics']['task004_sample1'].update(rm['task004_sample1']);m['current_candidate_method_matched_metrics']['task004_sample6'].update(rm['task004_sample6']);m['current_candidate_method_matched_metrics']['task004_sample9'].update(rm['task004_sample9']);mp.write_text(json.dumps(m,indent=2)+'\n')
# Append report clarification.
rep=r/'report.md';txt=rep.read_text();section='''\n\nAbFlow's exact CDR-H3 C-alpha RMSD implementation was also applied to the current models: raw (un-Kabsch-aligned) values were 38.241, 39.858 and 33.095 Å for samples 1, 6 and 9; Kabsch-aligned values were 3.336, 3.315 and 3.205 Å. Both scopes are above the reproduced AbFlow 60-case means (8.263 Å raw and 1.647 Å Kabsch-aligned), so the current candidates do not outperform the reproduced structural RMSD baseline.\n'''
if "AbFlow's exact CDR-H3 C-alpha RMSD implementation" not in txt:rep.write_text(txt+section)
print('updated CDRH3 RMSD comparison')