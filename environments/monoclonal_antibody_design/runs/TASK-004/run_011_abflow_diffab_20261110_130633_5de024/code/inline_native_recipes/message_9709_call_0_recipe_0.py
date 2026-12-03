from pathlib import Path
import csv
base=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results')
# task 002: add explicit missing benchmark rows
p=base/'task_002_pdl1_epitope_targeted_scfv_design/20261110_rf_antibody_boltz2/benchmark_comparison.csv'
with p.open(newline='') as f:rows=list(csv.DictReader(f));fields=list(rows[0])
rows += [
 {'metric':'Interface similarity (iAlign IS)','published_value':'≤0.2','executed_value':'UNAVAILABLE','unit_or_scale':'IS score','scope':'Germinal PD-L1 scFv novelty against PDB/OAS known complexes and design set','comparability':'not_reproduced','source_or_evidence':'benchmark task file; exact iAlign/database inputs not retained'},
 {'metric':'AF-M iPAE / AF3 PAE filter','published_value':'iPAE <0.35; PAE <8 Å','executed_value':'UNAVAILABLE','unit_or_scale':'confidence/error threshold','scope':'Germinal design-stage and AF3 final filters','comparability':'not_comparable','source_or_evidence':'benchmark task file; Boltz-2 ipDE is not PAE'},
 {'metric':'PD-L1 designs passing Germinal filters','published_value':'470','executed_value':'20 generated; 10 evaluated; 5 shortlisted','unit_or_scale':'count','scope':'Campaign yield vs this single RF-Antibody fallback run','comparability':'not_comparable','source_or_evidence':'benchmark task file; candidates.csv'},
]
with p.open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(rows)
# task 003: add candidate-level AAR rows with explicit non-comparability
p=base/'task_003_pd1_framework_guided_cdr_design/20261110_local_proteinmpnn_boltz2/benchmark_comparison.csv'
with p.open(newline='') as f:rows=list(csv.DictReader(f));fields=list(rows[0])
rows += [
 {'record_type':'local_candidate','metric':'task003_cand2_CDR_H3_AAR','value':'0.300','unit_or_scale':'AAR','scope':'H965 native AKEYINTFTY; 10-residue single-case comparison','status':'available_not_dataset_comparable','source_or_evidence':'evidence/task003_candidate_aar.json'},
 {'record_type':'local_candidate','metric':'task003_cand9_CDR_H3_AAR','value':'0.300','unit_or_scale':'AAR','scope':'H965 native AKEYINTFTY; 10-residue single-case comparison','status':'available_not_dataset_comparable','source_or_evidence':'evidence/task003_candidate_aar.json'},
 {'record_type':'local_candidate','metric':'task003_cand11_CDR_H3_AAR','value':'0.200','unit_or_scale':'AAR','scope':'H965 native AKEYINTFTY; 10-residue single-case comparison','status':'available_not_dataset_comparable','source_or_evidence':'evidence/task003_candidate_aar.json'},
]
with p.open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(rows)
# task 003 report append
r=base/'task_003_pd1_framework_guided_cdr_design/20261110_local_proteinmpnn_boltz2/report.md';txt=r.read_text()
section='''\n\n## Additional candidate-level AAR calculation\n\nUsing the retained native H965 CDR-H3 `AKEYINTFTY`, exact position identity was computed for the three structure-evaluated candidates. The values are descriptive single-case reconstruction scores, not a reproduction of the paper's SAbDab-22-DesignAb n=50 benchmark.\n\n| Candidate | CDR-H3 AAR |\n|---|---:|\n| task003_cand2 | 0.300 |\n| task003_cand9 | 0.300 |\n| task003_cand11 | 0.200 |\n\nThe paper's 0.317 value remains unavailable for direct reproduction because the held-out dataset and evaluation set are not present.\n'''
if '## Additional candidate-level AAR calculation' not in txt:r.write_text(txt+section)
print('benchmark csv updates complete')