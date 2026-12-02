import json, re
from pathlib import Path

raw = Path('/home/boltzmann10/.sci/cache/spillover/call_-7078825081333347650.txt').read_text()
data = json.loads(json.loads(raw)['content'])

modules = {m['id']: (m['domain'], m['title']) for m in data['modules']}
tools = data['tools']
print(f"total tools: {len(tools)}, modules: {len(modules)}\n")

used_jobs = set()          # Boltzmann jobs actually used in task_016 (none)
used_skills = ['antibmpnn-smoke-tests','antibody-design-benchmark','antibody-stability-ddg',
               'antibody-task-packaging','paired-antibody-generation','fixed-framework-cdr-design',
               'protenix-mab-design','boltzmann-artifact-retrieval','boltzmann-workflow-design']

# Which catalog jobs map to stages of THIS task (sampling / structure / evaluation)?
stage_map = {
    'generation (IgDesign-style CDR redesign)': ['antibody_cdr_redesign','antibody_sequence_redesign','antibody_binding_affinity','antibody_developability','antibody_humanization'],
    'structure prediction (ABB2/ABB3/ESMFold)': ['structure_prediction','boltz_structure_prediction','protein_structure_prediction','antibody_structure_prediction'],
    'complex/docking': ['boltz_antibody_antigen','antibody_antigen_docking','protein_docking'],
}
for label, keys in stage_map.items():
    hits = [t for t in tools if any(k in t for k in keys)]
    print(f"--- {label} ---")
    for h in hits: print(f"  {h}  [{modules.get(tools[h].get('module_id'),('?','?'))[1]}]")
    if not hits: print("  (no exact match)")
    print()
