from sci_tools import terminal, write_file
run = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design/run_001_ppiflow_antibmpnn_boltz2"
raw = f"{run}/evaluation/native/prodigy"
cmd = f"""
echo "=== breakdown of no-contact failures by role ===";
echo -n "on_target failures: "; grep -l 'No contacts found' {raw}/*.stderr.txt | grep -c 'on_target' || true;
echo -n "decoy failures: "; grep -l 'No contacts found' {raw}/*.stderr.txt | grep -c 'decoy' || true;
echo "=== parent pose contact check ===";
/home/boltzmann10/anaconda3/envs/struct-filter/bin/prodigy -q {run}/evaluation/structures/assessment/parent_on_HA_complex.pdb --selection A B 2>&1 | tail -3;
echo "--- parent on RSV ---";
/home/boltzmann10/anaconda3/envs/struct-filter/bin/prodigy -q {run}/evaluation/structures/assessment/parent_on_RSV_complex.pdb --selection A T 2>&1 | tail -3;
echo "=== HA candidate on-target affinity lines (count) ===";
grep -lh 'Predicted binding affinity' {raw}/*__HA__on_target.stdout.txt | wc -l;
echo "=== RSV candidate on-target affinity lines (count) ===";
grep -lh 'Predicted binding affinity' {raw}/*__RSV__on_target.stdout.txt | wc -l;
"""
out = terminal(cmd, timeout=120)
print(out["output"][:4000])
