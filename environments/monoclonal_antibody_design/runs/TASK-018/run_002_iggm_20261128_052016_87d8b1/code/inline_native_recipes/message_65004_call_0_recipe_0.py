import json, subprocess, pathlib
run=pathlib.Path('/home/boltzmann10/new_agent_scienece_env/antibody_design/src/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z')
manifest={
 "session_id":"20261128_052016_87d8b1",
 "state":"main_current_session_tool_inventory",
 "tools":[
  {"name":"delegate_task","kind":"native","grants":["antibody-specialist-v2","monoclonal-research-coordinator","named five research/review workers"]},
  {"name":"terminal","kind":"native","grants":["local shell, conda envs incl iggm_06abc563, pdbs, ledgers"]},
  {"name":"read_file","kind":"native","grants":["local text/PDF/doc extraction"]},
  {"name":"write_file","kind":"native","grants":["local artifact authoring"]},
  {"name":"patch","kind":"native","grants":["local edits"]},
  {"name":"search_files","kind":"native","grants":["local search"]},
  {"name":"web_search","kind":"native","grants":["web literature search"]},
  {"name":"web_extract","kind":"native","grants":["web page/PDF extraction"]},
  {"name":"browser_exec","kind":"native","grants":["browser navigation/JS DOM read"]},
  {"name":"execute_code","kind":"native","grants":["programmatic multi-tool python"]},
  {"name":"skill_view","kind":"native","grants":["skills"]},
  {"name":"boltzmann_submit","kind":"deferred_plugin","grants":["Boltzmann platform-tools jobs"]},
  {"name":"boltzmann_status","kind":"deferred_plugin","grants":["poll accepted jobs"]},
  {"name":"boltzmann_upload","kind":"deferred_plugin","grants":["upload validated inputs"]},
  {"name":"boltzmann_download","kind":"deferred_plugin","grants":["download job artifacts"]},
  {"name":"boltzmann_fetch_tool_log","kind":"deferred_plugin","grants":["job logs"]},
  {"name":"clarify","kind":"native","grants":["user decision dialog"]},
  {"name":"tool_search","kind":"native","grants":["deferred tool discovery"]},
  {"name":"cronjob_manage","kind":"deferred","grants":["scheduling local-only"]}
 ],
 "limitation":"Manual inventory of the actual current MAIN tool list; session pin not persisted. No live execution/authorization proof."
}
p=run/'research'/'main_tool_manifest.json'; p.write_text(json.dumps(manifest,indent=2)+'\n')
cmd=['python3','/home/boltzmann10/.sci/skills/monoclonal-main-execution/scripts/export_tool_catalog.py',
 '--home','/home/boltzmann10/.sci','--session-id','20261128_052016_87d8b1',
 '--boltzmann-catalog','/home/boltzmann10/.sci/installs/5e04752af021f2a7/environments/0e455678de25453da64d919392205c35/workspace/plugins/boltzmann/skills/boltzmann-tools/references/tool-contracts.v1.json',
 '--output',str(run/'research'/'tool_catalog.json')]
r=subprocess.run(cmd,capture_output=True,text=True)
print('rc',r.returncode, r.stdout[:500], r.stderr[:500])
# merge manual manifest into sidecar
s=run/'research'/'tool_catalog.main_session.json'
d=json.loads(s.read_text()); d['state']='main_current_session_manifest'; d['tools']=manifest['tools']; d['session_id']=manifest['session_id']; d['limitation']=manifest['limitation']
s.write_text(json.dumps(d,indent=2)+'\n')
print('exported', [str(x) for x in (run/'research').glob('*')])
