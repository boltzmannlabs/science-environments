from sci_tools import terminal
cmd = """
echo "=== OASis expansion ===";
ls -la /home/boltzmann10/.sci/cache/scratch/OASis_9mers_v1.db 2>/dev/null;
screen -ls | grep t6_oasis || echo "screen ended";
echo "=== aggrescan config template ===";
find /home/boltzmann10/anaconda3/envs/aggrescan3d_py27 -name 'config*.ini' -o -name '*config*' 2>/dev/null | head -10;
echo "=== quick aggrescan test ===";
run=/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design/run_001_ppiflow_antibmpnn_boltz2;
cd /tmp && timeout 120 /home/boltzmann10/anaconda3/envs/aggrescan3d_py27/bin/aggrescan -i $run/evaluation/structures/canonical/nanobody_ha_0_canonical.pdb -o /tmp/a3d_test 2>&1 | tail -20;
echo "--- outputs ---"; ls -la /tmp/a3d_test* 2>/dev/null | head;
"""
out = terminal(cmd, timeout=240)
print(out["output"][:5000])
