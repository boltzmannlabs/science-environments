from sci_tools import terminal
run = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design/run_001_ppiflow_antibmpnn_boltz2"
p = f"{run}/evaluation/structures/canonical/nanobody_ha_0_canonical.pdb"
cmd = f"""
cd /home/boltzmann10/.sci/cache/scratch && timeout 180 /home/boltzmann10/anaconda3/envs/aggrescan3d_py27/bin/aggrescan -i {p} -w /home/boltzmann10/.sci/cache/scratch/a3d_test -v 0 2>&1 | tail -20;
echo "=== a3d outputs ==="; find /home/boltzmann10/.sci/cache/scratch/a3d_test -type f 2>/dev/null | head -30;
"""
out = terminal(cmd, timeout=300)
print(out["output"][:6000])
