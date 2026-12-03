from pathlib import Path
p = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task1_subagent/execution/rebuild_ledger_versioned.py")
t = p.read_text()
t = t.replace('''if not (DST/'research_artifacts').exists():
    _shutil.copytree(SRC/'research_artifacts', DST/'research_artifacts')''',
'''for _d in ('research_artifacts', 'run_002_igdesign_codesign'):
    if not (DST/_d).exists():
        _shutil.copytree(SRC/_d, DST/_d)
for _f in ('S0_evidence.json','S1_evidence.json','S2_evidence.json','S3_evidence.json',
           'S5_evidence.json','S6_evidence.json','S7_evidence.json','S8_evidence.json','S9_evidence.json',
           'S3_replacement.json','S5_replacement.json','review_receipt.json'):
    if not (DST/_f).exists() and (SRC/_f).exists():
        _shutil.copy2(SRC/_f, DST/_f)''')
t = t.replace('''    ev = SRC/f'{sid}_evidence.json'
    if sid=='S3_ev0_reference_lane_v2': ev = SRC/'S3_evidence.json'
    if sid=='S5_structure_candidates_v2': ev = SRC/'S5_evidence.json'
    run('validate','--stage',sid,'--evidence',str(ev))''',
'''    short = {'S0_prep_freeze':'S0','S1_generate_igdesign':'S1','S2_candidate_qc':'S2',
             'S3_ev0_reference_lane_v2':'S3','S5_structure_candidates_v2':'S5',
             'S6_confidence_energy':'S6','S7_retention_geometry':'S7',
             'S8_benchmark_shortlist_bundle':'S8','S9_publish_env_package':'S9'}[sid]
    run('validate','--stage',sid,'--evidence',str(DST/f'{short}_evidence.json'))''')
p.write_text(t)
print("script fixed")
