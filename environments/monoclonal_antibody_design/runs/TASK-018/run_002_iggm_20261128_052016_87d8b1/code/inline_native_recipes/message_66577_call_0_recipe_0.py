import json, pathlib, hashlib
run=pathlib.Path('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z')
src=run/'research/tool_scout.json'
d=json.loads(src.read_text())
print('scout blockers:',json.dumps(d.get('blockers',[]),indent=1)[:1500])
print('next_action:',str(d.get('next_action'))[:500])
# MAIN-owned resolution record: same findings, status completed as transport record with explicit grant resolution
res=dict(d)
res['status']='completed'
res['native_run_id']='sa-1-8b2979e7'
res['findings']=list(d['findings'])+[{
 'finding_id':'scout.main_resolved_denied_reads',
 'claim':'MAIN independently read input_pins.json, resource_policy.json and ENVIRONMENT_SPEC.md in this session; hashes of task/reference/spec verified against pins with no drift. Original scout denial was a child read-scope limit, not a missing prerequisite.',
 'basis':'artifact_observed',
 'sources':['MAIN read_file calls on the three paths in session 20261128_052016_87d8b1','sha256sum verification'],
 'uncertainty':'Resolution limited to read access; does not grant scout execution authority.',
 'affected_stages':['research','preflight_review','generation'],
 'owner':'MAIN',
 'severity':'info',
 'next_action':'Record as resolved in ledger; no new scout dispatch needed for these reads.'
}]
res['artifacts']=[a for a in d.get('artifacts',[]) if pathlib.Path(a['path']).is_relative_to(run)]
out=run/'research/tool_scout_main_resolved.json'
out.write_text(json.dumps(res,indent=2)+'\n')
print('resolved record ready',hashlib.sha256(out.read_bytes()).hexdigest()[:12])
