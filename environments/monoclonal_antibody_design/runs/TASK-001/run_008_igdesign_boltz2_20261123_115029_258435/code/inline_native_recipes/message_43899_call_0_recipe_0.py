from pathlib import Path
p = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task1_subagent/execution/run_002_igdesign_codesign/code/s6_s7_metrics.py")
t = p.read_text()
# move MASK definitions above _loop_cdr_map usage (they now follow it)
t = t.replace('''LOOP_CDR = _loop_cdr_map()
MASK_VH = [(26, 33), (51, 58), (97, 109)]
MASK_VL = [(27, 32), (50, 52), (89, 97)]''',
'''MASK_VH = [(26, 33), (51, 58), (97, 109)]
MASK_VL = [(27, 32), (50, 52), (89, 97)]
LOOP_CDR = _loop_cdr_map()''')
p.write_text(t)
print("order fixed")
