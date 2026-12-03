import json, hashlib
from pathlib import Path
E = Path('.')
T = 'task_004_lcat_reference_fab_cdrh3_reconstruction'
RUN1 = 'run_001_abflow_h3_reconstruction'
RUN4 = 'run_004_abflow_multi_cdr'

# --- fix run_001 tool_calls: add status, selection_reason; params for c9
p1 = E/'configs'/T/f'{RUN1}.json'
cfg = json.load(open(p1))
FIX = {
 'c1': ('completed','selection: local masking driver (no platform capability for dataset-entry surgery)'),
 'c2': ('completed','diagnostic pilot pool; superseded for ranking by c5 regeneration (bug), sequences valid'),
 'c3': ('completed','selection: paper Table-1 protocol run (1-shot, authors default seed)'),
 'c4': ('completed_with_defect','superseded by c5: pmets capture bug blanked ranks 9-32'),
 'c5': ('completed','selection: deterministic regeneration isolating the code fix from sampling'),
 'c6': ('completed','selection: freeze-before-score contract requirement'),
 'c7': ('failed','recovered in c8 via PATH fix'),
 'c8': ('completed','selection: authors evaluator — the benchmark-comparable scoring path'),
 'c9': ('completed','selection: reproducible bundle assembly'),
}
for st in cfg['stages']:
    for tc in st.get('tool_calls',[]):
        if tc['call_id'] in FIX:
            tc['status'], tc['selection_reason'] = FIX[tc['call_id']]
        if tc['call_id']=='c9':
            tc['parameters'] = {'include_diagnostics': False, 'bundles': ['lcat_results']}
            tc['parameter_descriptions'] = {'include_diagnostics': 'smoke/prev pools excluded from the deliverable bundle (retained in workspace)', 'bundles': 'task-md bundle layout'}
p1.write_text(json.dumps(cfg, indent=2)+'\n')
# refresh run.yaml hash
y = E/'src'/T/RUN1/'run.yaml'
yt = y.read_text()
old = yt.split('sha256: ')[1].split('\n')[0]
y.write_text(yt.replace(old, hashlib.sha256(p1.read_bytes()).hexdigest()))

# --- fix run_004 mc5 params
p4 = E/'configs'/T/f'{RUN4}.json'
c4 = json.load(open(p4))
for st in c4['stages']:
    for tc in st.get('tool_calls',[]):
        if tc['call_id']=='mc5':
            tc['parameters'] = {'per_run_tree': True, 'planning_updates': True}
            tc['parameter_descriptions'] = {'per_run_tree': 'write full §6 results tree for this run', 'planning_updates': 'update all planning tables to 4 designed / 2 selected / 2 executed'}
p4.write_text(json.dumps(c4, indent=2)+'\n')
y = E/'src'/T/RUN4/'run.yaml'
yt = y.read_text()
old = yt.split('sha256: ')[1].split('\n')[0]
y.write_text(yt.replace(old, hashlib.sha256(p4.read_bytes()).hexdigest()))

# --- planning-record logs for unexecuted runs
for run, why in [
  ('run_002_diffab_local', 'not_selected'),
  ('run_003_antibmpnn_native_backbone', 'blocked'),
]:
    d = E/'src'/T/run/'logs'
    d.mkdir(exist_ok=True)
    (d/'execution_summary.md').write_text(f"""# execution_summary — {run} ({why})

- Workflow designed as part of the 4-workflow plan (see run_001 planning table); NOT executed; no tool activity, no candidates, no results.
- Reason (full detail in workflow.md and config JSON non_execution_record): {'no installed DiffAb evaluation stack (IgFold+HDock+Rosetta) and no comparable published column for local DiffAb output' if run.startswith('run_002') else 'AntiBMPNN fixed-backbone design requires native CDR-H3 loop coordinates, which the task isolation contract withholds'}.
- What would permit execution: {'DiffAb checkpoint + benchmark-standardized evaluation stack installation and a declared separate comparator protocol' if run.startswith('run_002') else 'relaxing the task to a native-backbone-conditioned protocol (a different, easier task) — not authorized here'}.
- Records: [workflow.md](../workflow.md) | [config JSON](../../../../configs/{T}/{run}.json)
- No agent_scientist_log.md: no execution activity existed; this summary is the planning record (retrospective, labelled as such).
""")
print('fixed all 13')
