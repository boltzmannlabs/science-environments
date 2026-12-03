from pathlib import Path
import csv,json,re
base=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design')
tasks={
 'task_002_pdl1_epitope_targeted_scfv_design':'20261110_rf_antibody_boltz2',
 'task_003_pd1_framework_guided_cdr_design':'20261110_local_proteinmpnn_boltz2',
 'task_004_lcat_reference_fab_cdrh3_reconstruction':'20261111_lcat_cdrh3_multworkflow',
 'task_005_gal3bp_glycan_aware_interface_refinement':'20261110_cdrh3_boltz2_glycan_prodigy',
}
for task,run in tasks.items():
    b=base/'benchmark/monoclonal_antibody_design'/f'{task}.md'
    r=base/'results'/task/run
    print('\n###',task)
    text=b.read_text()
    print('benchmark_sections=',re.findall(r'^## (.+)$',text,re.M))
    with (r/'benchmark_comparison.csv').open(newline='') as f:
        rows=list(csv.DictReader(f))
    print('comparison_rows=',len(rows))
    # print all status-ish rows
    for x in rows:
        vals=' | '.join(str(x.get(k,'')) for k in ['metric','published_value','executed_value','comparability','status'])
        print(' ',vals)
    v=json.loads((r/'evidence/validation.json').read_text())['validation']
    print('validation=',v['validation_status'],'issues=',v['issues'])
    m=json.loads((r/'metrics.json').read_text())
    print('metrics_top_keys=',list(m.keys()))
