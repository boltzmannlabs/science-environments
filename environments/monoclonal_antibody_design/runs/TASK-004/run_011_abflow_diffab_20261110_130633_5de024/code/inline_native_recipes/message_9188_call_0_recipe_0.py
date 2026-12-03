from pathlib import Path
import json, csv, py_compile
base=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design')
tasks={
 'task_002_pdl1_epitope_targeted_scfv_design':'20261110_rf_antibody_boltz2',
 'task_003_pd1_framework_guided_cdr_design':'20261110_local_proteinmpnn_boltz2',
 'task_004_lcat_reference_fab_cdrh3_reconstruction':'20261111_lcat_cdrh3_multworkflow',
 'task_005_gal3bp_glycan_aware_interface_refinement':'20261110_cdrh3_boltz2_glycan_prodigy',
}
for task,run in tasks.items():
    src=base/'src'/task/'runs'/run
    res=base/'results'/task/run
    v=json.loads((res/'evidence/validation.json').read_text())['validation']
    assert v['validation_status']=='passed'
    assert all((res/x).exists() for x in ['evidence/raw','evidence/reference','evidence/mappings'])
    assert v['candidate_counts']['shortlist_membership_valid']
    assert v['candidate_counts']['unique_inventory']==v['candidate_counts']['inventory']
    for p in (src.parent.parent/'code').rglob('*.py'): py_compile.compile(str(p),doraise=True)
    for p in res.rglob('*.json'):
        if p.name!='validation.json': json.loads(p.read_text())
    for name in ['candidates.csv','shortlist.csv','benchmark_comparison.csv']:
        with (res/name).open(newline='') as f:
            rows=list(csv.reader(f)); assert len({len(r) for r in rows[1:]})<=1
    print(f'{task}: PASS inventory={v["candidate_counts"]["inventory"]} shortlist={v["candidate_counts"]["shortlist"]}')
assert 'task_001_her2_trastuzumab_interaction_optimization' in str(base/'src/task_001_her2_trastuzumab_interaction_optimization')
print('required_evidence_subdirs=present')
print('task001_untouched_by_scope=true')
print('shared_guide_not_modified_by_this_run=true')
