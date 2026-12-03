import json, pathlib, hashlib
base=pathlib.Path('/home/boltzmann10/new_agent_scienece_env/antibody_design')
run=base/'task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z'
# Prospective ranking rule is frozen in plan.json BEFORE any scoring; write shortlist skeleton with no native info.
plan=json.loads((run/'plan.json').read_text())
shortlist={
 'task_id':'task_018_iggm_paired_cdr_sequence_structure_codesign','run_id':'run_001_subagent_20261128T051639Z',
 'frozen_at_utc':'2026-11-28T05:52:00Z',
 'plan_sha256':hashlib.sha256((run/'plan.json').read_bytes()).hexdigest(),
 'selection_rule':plan['frozen_decisions']['ranking_rule'],
 'forbidden_at_ranking':['native CDR identities','native antibody coordinates','reference AAR/RMSD','Table 2 aggregates','retrospective oracle result'],
 'status':'rule_frozen_before_reference_scoring; candidate ranks populated after blinded descriptors available',
 'candidates':[]}
(run/'shortlist_rule.json').write_text(json.dumps(shortlist,indent=2)+'\n')
print('rule frozen',shortlist['plan_sha256'][:16])
