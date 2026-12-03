import csv, json, pathlib
base=pathlib.Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_003_pd1_framework_guided_cdr_design/20261110_local_proteinmpnn_boltz2/evidence/tfold_reproduction')
metrics=json.loads((base/'metrics.json').read_text())
assert metrics['screening']['completed_n']==745
assert metrics['screening']['failed_n']==0
assert metrics['cdr_h3_recovery']['completed_n']==50
assert metrics['cdr_h3_recovery']['failed_n']==0
with (base/'benchmark_metric_comparison.csv').open() as f:
 rows=list(csv.DictReader(f))
assert len(rows)==9
print('validated_metrics',metrics['screening']['executed_auroc'],metrics['screening']['executed_enrichment'],metrics['cdr_h3_recovery']['executed_macro_aar'])
print('comparison_rows',len(rows))
print('checksums',sum(1 for _ in (base/'checksums.sha256').open()))
