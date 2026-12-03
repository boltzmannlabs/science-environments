import json, hashlib
from pathlib import Path
root = Path('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task3_subagent/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison')
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
# import-return needs a handoff-schema record; only phase_review conforms. Build conforming wrappers for the 4 leaf files (append-only, never edit leaf bytes).
wraps = {
 'antigen_context_run004.json': ('antigen-researcher-v2','sa-0-0cc03dff'),
 'tool_evidence_run004.json': ('antibody-tool-scout-v2','sa-1-ae8be1e8'),
 'benchmark_protocol_run004.json': ('monoclonal-benchmark-analyst','sa-0-78e185ce'),
 'workflow_portfolio_run004.json': ('antibody-workflow-scientist-v2','sa-0-bec2324a'),
}
out = []
for fname,(worker,nid) in wraps.items():
    rel = 'research/'+fname
    h = sha(root/rel)
    rec = {'schema_version':'2.0','task_id':'task_003_pd1_framework_guided_cdr_design','run_id':'run_004_diffab_igdesign_comparison',
           'phase':'research','worker':worker,'status':'completed','scientific_execution_performed':False,
           'findings':[],'artifacts':[{'path':rel,'sha256':h}],'blockers':[],
           'native_run_id':nid,
           'next_action':'Imported by MAIN for research coverage; content preserved in the referenced artifact.'}
    wpath = root/('research/wrapped_'+fname)
    wpath.write_text(json.dumps(rec, indent=2)+'\n')
    out.append(wpath.name)
print(out)