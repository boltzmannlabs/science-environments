from sci_tools import terminal
run = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design/run_001_ppiflow_antibmpnn_boltz2"
raw = f"{run}/evaluation/native/prodigy"
cmd = f"""
echo "=== rc=1 stderr samples ===";
for f in nanobody_ha_3__HA__decoy nanobody_ha_7__HA__decoy nanobody_rsva_9__RSV__decoy; do echo "--- $f ---"; cat {raw}/$f.stderr.txt 2>/dev/null | tail -12; done;
echo "=== count rc != 0 ===";
grep -c 'None' {run}/logs/prodigy_all.log;
echo "=== affinity lines sample ===";
grep -h 'Predicted binding affinity' {raw}/nanobody_ha_0__HA__on_target.stdout.txt {raw}/antibmpnn_00__HA__on_target.stdout.txt;
"""
out = terminal(cmd, timeout=60)
print(out["output"][:5000])
