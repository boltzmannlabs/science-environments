from sci_tools import terminal
run = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design/run_001_ppiflow_antibmpnn_boltz2"
cmd = f"""
echo "=== aggrescan help top ===";
/home/boltzmann10/anaconda3/envs/aggrescan3d_py27/bin/aggrescan -h 2>&1 | head -45;
echo "=== aggrescan run test (correct args) ===";
cd /home/boltzmann10/.sci/cache/scratch && timeout 180 /home/boltzmann10/anaconda3/envs/aggrescan3d_py27/bin/aggrescan -i $run/evaluation/structures/canonical/nanobody_ha_0_canonical.pdb -v 0 2>&1 | tail -20;
echo "=== outputs in scratch ===";
find /home/boltzmann10/.sci/cache/scratch -maxdepth 2 -iname '*a3d*' -o -iname '*aggrescan*' 2>/dev/null | head -20;
"""
out = terminal(cmd, timeout=300)
print(out["output"][:6000])
