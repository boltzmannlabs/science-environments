import re
from pathlib import Path
root = Path('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task3_subagent/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison')
rep = root/'pd1_results/report.md'
s = rep.read_text()
s2 = s.replace("frozen {sel['selection_freeze_timestamp']}", "frozen 2026-11-23T18:54:26Z")
assert s2 != s
# fix 33/62 and 43/62 -> evaluated-candidate denominators (46)
s3 = s2.replace("**33/62** exceed the matched H965 ipTM and **43/62** exceed D12", "**33/46** exceed the matched H965 ipTM and **43/46** exceed D12")
assert s3 != s2
s4 = s3.replace("3. 33/62 candidates exceed", "3. 33/46 evaluated candidates exceed")
assert s4 != s3
rep.write_text(s4)
print('report fixed: freeze ts rendered; denominators 62->46 (evaluated candidates only)')
# also fix the same denominator logic inside the generator script for provenance
gen = root/'runs/EVAL/r1_build_report.py'
g = gen.read_text()
g2 = g.replace('L(f"Of the evaluated candidates, **{{above_h}}/{{len(cands)}}** exceed the matched H965 ipTM and **{{above_d}}/{{len(cands)}}** exceed D12', 'L(f"Of the evaluated candidates, **{{above_h}}/{{len([c for c in cands if c.get(\'best_iptm\') is not None])}}** exceed the matched H965 ipTM and **{{above_d}}/{{len([c for c in cands if c.get(\'best_iptm\') is not None])}}** exceed D12')
g3 = g2.replace('L(f"3. {{above_h}}/{{len(cands)}} candidates exceed', 'L(f"3. {{above_h}}/{{len([c for c in cands if c.get(\'best_iptm\') is not None])}} evaluated candidates exceed')
g4 = g3.replace("L(\"## Pre-registered shortlist (frozen {{sel['selection_freeze_timestamp']}})\")", "L(f\"## Pre-registered shortlist (frozen {{sel['selection_freeze_timestamp']}})\")")
gen.write_text(g4)
import subprocess
r = subprocess.run(['python3','-m','py_compile',str(gen)],capture_output=True,text=True)
print('generator recompile:', 'OK' if r.returncode==0 else r.stderr[-300:])
print('note: metrics.json candidates list contains all 62 (unscored gate-fails have best_iptm null); report now states 33/46 of evaluated')