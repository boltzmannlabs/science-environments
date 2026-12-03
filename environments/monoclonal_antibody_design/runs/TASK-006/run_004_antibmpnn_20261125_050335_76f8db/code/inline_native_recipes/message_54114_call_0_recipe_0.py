from sci_tools import terminal, write_file
run = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design/run_001_ppiflow_antibmpnn_boltz2"

cmd = """
echo "=== human Ig reference collections for humanness ===";
find /home/boltzmann10 -maxdepth 5 -type f \\( -iname '*oas*' -o -iname '*humanness*' -o -iname '*human*ig*' -o -iname '*9mer*' \\) 2>/dev/null | head -30;
echo "=== prodigy quick test on one HA complex ===";
/home/boltzmann10/anaconda3/envs/struct-filter/bin/prodigy -q --selection A B """+run+"""/wfA/generation/HA/nanobody_ha_0.pdb 2>&1 | tail -5;
echo "=== prodigy quick test on one RSV complex ===";
/home/boltzmann10/anaconda3/envs/struct-filter/bin/prodigy -q --selection A T """+run+"""/wfA/generation/RSV_A/nanobody_rsva_0.pdb 2>&1 | tail -5;
"""
out = terminal(cmd, timeout=180)
print(out["output"][:6000])
