from pathlib import Path
import ast
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
p = ROOT/"code/s08_md.py"; t = p.read_text()
t = t.replace('''print("GPU lock: held by the scheduler runner for this bounded stage (inherited fd); no self-flock", flush=True)

try:
    def load_pdb(path):''', '''print("GPU lock: held by the scheduler runner for this bounded stage (inherited fd); no self-flock", flush=True)

def load_pdb(path):''')
p.write_text(t)
try:
    ast.parse(t); print("syntax OK now")
except SyntaxError as e:
    print("still broken:", e.lineno, e.msg)