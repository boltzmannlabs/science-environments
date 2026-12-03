from sci_tools import terminal
run = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design/run_001_ppiflow_antibmpnn_boltz2"
cmd = f"""
echo "=== THR OG issue residue in antibmpnn_00 ===";
grep -n ' THR A' {run}/evaluation/structures/assessment/antibmpnn_00_on_HA.pdb | head -5;
echo "=== same position in parent pose ===";
grep -n ' THR A' {run}/evaluation/structures/assessment/parent_on_HA_complex.pdb | head -5;
echo "=== compare residue at parent pos 26+ region ===";
grep -E ' A  (26|27|28) ' {run}/evaluation/structures/assessment/antibmpnn_00_on_HA.pdb | head -20;
"""
out = terminal(cmd, timeout=60)
print(out["output"][:3000])
