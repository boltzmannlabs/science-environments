from sci_tools import terminal, write_file
# Examine what the original parent residue at pos 28 was (should tell us atom-name mismatch source)
run = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design/run_001_ppiflow_antibmpnn_boltz2"
cmd = f"""
echo "=== parent pose residue 28 atoms ===";
grep -E ' A  28 ' {run}/evaluation/structures/assessment/parent_on_HA_complex.pdb;
echo "=== parsers differ? run prodigy on parent pose again ===";
/home/boltzmann10/anaconda3/envs/struct-filter/bin/prodigy -q {run}/evaluation/structures/assessment/parent_on_HA_complex.pdb --selection A B 2>&1 | tail -3;
echo "=== element column check on antibmpnn THR OG ===";
grep ' OG  THR A  28' {run}/evaluation/structures/assessment/antibmpnn_00_on_HA.pdb | od -c | head -4;
"""
out = terminal(cmd, timeout=60)
print(out["output"][:3000])
