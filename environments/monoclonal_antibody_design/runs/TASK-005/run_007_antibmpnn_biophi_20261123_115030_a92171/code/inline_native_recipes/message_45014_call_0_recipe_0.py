from pathlib import Path
import ast
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
p = ROOT/"code/s08_md.py"; t = p.read_text()
lines = t.split("\n")
# Rewrite the whole file cleanly from the current content minus the broken region
# Simplest: reconstruct the driver without try/finally and with one indentation level removed for the body
start = t.index('print("GPU lock: held by the scheduler runner')
head = t[:start]
body_start = t.index("def load_pdb(path):")
body = t[body_start:]
# body currently indented one level (was inside try). De-indent by 4 spaces where line starts with 4 spaces and is not blank.
fixed_lines = []
in_str = False
for l in body.split("\n"):
    if l.startswith("    ") and not l.startswith("     ") is False:
        pass
    fixed_lines.append(l[4:] if l.startswith("    ") else l)
body = "\n".join(fixed_lines)
new = head + 'print("GPU lock: held by the scheduler runner for this bounded stage (inherited fd); no self-flock", flush=True)\n\n' + body
p.write_text(new)
try:
    ast.parse(new); print("syntax OK")
except SyntaxError as e:
    print("broken at", e.lineno, e.msg); print("\n".join(new.split("\n")[max(0,e.lineno-3):e.lineno+2]))