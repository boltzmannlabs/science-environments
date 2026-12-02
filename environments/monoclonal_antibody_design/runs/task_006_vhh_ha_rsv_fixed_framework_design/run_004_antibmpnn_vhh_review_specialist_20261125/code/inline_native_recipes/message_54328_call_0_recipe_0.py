from sci_tools import terminal
cmd = """
echo "=== OASis expansion progress ===";
ls -la /home/boltzmann10/.sci/cache/scratch/OASis_9mers_v1.db 2>/dev/null || echo "not yet";
screen -ls | grep t6_oasis || echo "screen ended";
echo "=== assessment structures built ===";
ls /home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design/run_001_ppiflow_antibmpnn_boltz2/evaluation/structures/assessment/ | head -20;
echo "count:"; ls /home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design/run_001_ppiflow_antibmpnn_boltz2/evaluation/structures/assessment/ | wc -l;
"""
out = terminal(cmd, timeout=60)
print(out["output"][:3000])
