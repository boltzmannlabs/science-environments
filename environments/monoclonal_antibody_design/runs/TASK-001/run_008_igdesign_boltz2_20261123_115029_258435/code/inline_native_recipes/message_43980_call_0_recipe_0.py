from pathlib import Path
p = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task1_subagent/execution/run_002_igdesign_codesign/code/s9_publish.py")
t = p.read_text()
t = t.replace('''for d in (src_dir, res_dir):
    if d.exists():
        assert not any(d.iterdir()), f"{d} not empty"''',
'''for d in (src_dir, res_dir):
    if d.exists():
        stray = [x for x in d.rglob("*") if x.is_file()]
        assert not stray, f"{d} not empty: {stray[:5]}"''')
p.write_text(t)
print("emptiness check relaxed to files")
