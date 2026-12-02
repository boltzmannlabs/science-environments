import json, os
root = '/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/'
# Leaf records: antigen has 25 artifacts — do any reference paths that include symlinked dirs or relative? Let's actually run verify() manually to catch the exact failing artifact
import sys, hashlib
sys.path.insert(0, '/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/skills/monoclonal-research-handoffs/scripts')
# jsonschema needed; use conda python instead. Just replicate artifact_path logic:
from pathlib import Path
task_root = Path(root).resolve(strict=True)
fails = []
for rec in ['antigen/antigen_research_001.json','tools/tool_scout_research_001.json','benchmark/benchmark_analyst_research_001.json','workflows/workflow_scientist_research_001.json','review/evidence_review_research_001.json']:
    d = json.load(open(root + 'research/' + rec))
    for row in d['artifacts']:
        p = Path(row['path'])
        p = (p if p.is_absolute() else task_root / p)
        try:
            pr = p.resolve(strict=True)
        except Exception as e:
            fails.append((rec, row['path'], 'resolve-fail'))
            continue
        if not pr.is_relative_to(task_root):
            fails.append((rec, row['path'], 'outside-root ' + str(pr)))
        elif not pr.is_file():
            fails.append((rec, row['path'], 'not-file'))
print(len(fails))
for f in fails[:10]: print(f)
# check for symlinks in the tree
for dirpath, dirnames, filenames in os.walk(root + 'research'):
    for name in filenames + dirnames:
        full = os.path.join(dirpath, name)
        if os.path.islink(full):
            print('SYMLINK:', full, '->', os.readlink(full))