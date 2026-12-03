from pathlib import Path
import csv, json, hashlib, py_compile, sys
base=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design')
tasks={
 'task_002_pdl1_epitope_targeted_scfv_design':'20261110_rf_antibody_boltz2',
 'task_003_pd1_framework_guided_cdr_design':'20261110_local_proteinmpnn_boltz2',
 'task_004_lcat_reference_fab_cdrh3_reconstruction':'20261111_lcat_cdrh3_multworkflow',
 'task_005_gal3bp_glycan_aware_interface_refinement':'20261110_cdrh3_boltz2_glycan_prodigy',
}
for task,run in tasks.items():
    src=base/'src'/task
    res=base/'results'/task/run
    val=json.loads((res/'evidence/validation.json').read_text())['validation']
    assert val['validation_status']=='passed', (task,val)
    assert val['candidate_counts']['unique_inventory']==val['candidate_counts']['inventory']
    assert val['candidate_counts']['shortlist_membership_valid']
    prov=json.loads((src/'runs'/run/'provenance.json').read_text())
    assert prov.get('task_id',prov.get('task'))==task
    assert prov.get('run_id')==run
    for p in res.rglob('*.json'):
        if p.name!='validation.json': json.loads(p.read_text())
    for p in [res/'candidates.csv',res/'shortlist.csv',res/'benchmark_comparison.csv']:
        with p.open(newline='') as f:
            rows=list(csv.reader(f)); assert rows and len(rows[0])==len(set(rows[0])); assert len({len(r) for r in rows[1:]})<=1
    for p in (src/'code').rglob('*.py'):
        py_compile.compile(str(p),doraise=True)
    manifest=json.loads((res/'evidence/mappings/path_manifest.json').read_text())
    for item in manifest['artifacts']:
        p=base/item['canonical_path']; h=hashlib.sha256(p.read_bytes()).hexdigest(); assert h==item['sha256'],p
    print(task, 'PASS', 'inventory=',val['candidate_counts']['inventory'], 'shortlist=',val['candidate_counts']['shortlist'])
print('all_assigned_tasks_pass')
