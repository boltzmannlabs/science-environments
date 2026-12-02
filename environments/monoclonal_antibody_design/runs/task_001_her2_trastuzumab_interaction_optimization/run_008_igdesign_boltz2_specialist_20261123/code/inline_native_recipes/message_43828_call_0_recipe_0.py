import re
from pathlib import Path
p = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task1_subagent/execution/run_002_igdesign_codesign/code/s6_s7_metrics.py")
t = p.read_text()
old = '''def prodigy_dg(pdb):
    r = subprocess.run([PRODIGY, pdb, "--selection", "A B"], capture_output=True, text=True)
    out = r.stdout + r.stderr
    for line in out.splitlines():
        if "Predicted binding affinity" in line:
            try:
                return float(line.split("(")[1].split("kcal")[0].strip())
            except Exception:
                pass
    # alternative output format
    import re
    m = re.search(r"([-\\d.]+)\\s*kcal/mol", out)
    return float(m.group(1)) if m else None'''
new = '''def prodigy_dg(pdb):
    r = subprocess.run([PRODIGY, str(pdb)], capture_output=True, text=True)
    out = r.stdout + r.stderr
    m = re.search(r"Predicted binding affinity \\(kcal\\.mol-1\\):\\s*([-\\d.]+)", out)
    return float(m.group(1)) if m else None'''
assert old in t
t = t.replace(old, new)
t = t.replace("import json, sys, subprocess, tempfile, shutil", "import json, sys, subprocess, tempfile, shutil, re")
p.write_text(t)
print("driver patched")
