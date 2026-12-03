from sci_tools import terminal
cmd = """
echo "=== find biophi oasis implementation anywhere ===";
find /home/boltzmann10 -path '*biophi*' -name '*.py' 2>/dev/null | grep -iE 'oasis|humanness|sapiens' | head -30;
echo "=== check biophi python in rl_biophi ===";
find /home/boltzmann10/anaconda3/envs/rl_biophi -type d -name 'biophi*' 2>/dev/null | head;
ls /home/boltzmann10/anaconda3/envs/rl_biophi/lib/python3.10/site-packages/ | grep -i biophi;
echo "=== OASis formula notes in research ===";
grep -rn -i 'oasis' /home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design/research/benchmark_analysis_plan.md | head -30;
"""
out = terminal(cmd, timeout=180)
print(out["output"][:6000])
