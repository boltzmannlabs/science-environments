from sci_tools import patch
N="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/alternatives_20261128T170632Z"
p=N+"/src/code/control_checks.py"
# rename module-level N to ROOT (not the region N in text); simplest: change the panel path line to absolute parent of N file
print(patch(p,'    panel = json.loads((R.parent / "results/panel.json").read_text())',
            '    panel = json.loads((Path(__file__).resolve().parents[2] / "results/panel.json").read_text())')["diff"])
print(patch(p,'    for line in (R.parent / "inputs/fv_osocimab.pdb").read_text().splitlines():',
            '    for line in (Path(__file__).resolve().parents[2] / "inputs/fv_osocimab.pdb").read_text().splitlines():')["diff"])