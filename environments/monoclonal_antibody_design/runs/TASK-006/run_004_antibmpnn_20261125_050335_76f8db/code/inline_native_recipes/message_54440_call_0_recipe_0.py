from sci_tools import terminal
run = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design/run_001_ppiflow_antibmpnn_boltz2"
raw = f"{run}/evaluation/native/prodigy"
cmd = f"""
echo "=== sample stdout ===";
cat {raw}/nanobody_ha_0__HA__on_target.stdout.txt;
echo "=== sample stderr ===";
cat {raw}/nanobody_ha_0__HA__on_target.stderr.txt;
echo "=== head of log ===";
head -20 {run}/logs/prodigy_all.log;
echo "=== result csv line ===";
head -3 {run}/evaluation/native/prodigy_results.csv;
"""
out = terminal(cmd, timeout=60)
print(out["output"][:4000])
