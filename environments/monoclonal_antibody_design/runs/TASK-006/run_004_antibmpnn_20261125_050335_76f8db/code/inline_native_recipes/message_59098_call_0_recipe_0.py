from sci_tools import terminal
cmd = """
echo "=== controller/native_helpers locations ===";
find /home/boltzmann10/MONOCLONAL_SUBAGENT -maxdepth 3 -type f \\( -name 'controller.py' -o -name 'native_helpers.py' -o -name '*.py' \\) | grep -iE 'controller|native' | head -30;
echo "=== task7 controller config for comparison ===";
cat /home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_6_12_20261124T111609Z/task7_subagent/controller.json | head -40;
echo "=== subagent-runs receipts for task6 run ids ===";
ls /home/boltzmann10/.sci/subagent-runs/ | grep -E 'sa-0-69012e35|sa-0-c8dae6c1|sa-0-d0434145|sa-1-d9983214' | head;
"""
out=terminal(cmd,timeout=60)
print(out["output"][:5000])
