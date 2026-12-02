from sci_tools import terminal
run = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design/run_001_ppiflow_antibmpnn_boltz2"
cmd = f"""
echo "=== pilot: biophi oasis on parent + 2 candidates ===";
mkdir -p {run}/evaluation/native/humanness/pilot;
head -8 {run}/evaluation/candidates/all_candidate_sequences.fasta > {run}/evaluation/native/humanness/pilot/pilot.fa;
grep -c '^>' {run}/evaluation/native/humanness/pilot/pilot.fa;
cd {run}/evaluation/native/humanness/pilot && timeout 240 env PYTHONPATH=/home/boltzmann10/NAGAJYOTHI/rl_tools_version2_real/external/BioPhi /home/boltzmann10/anaconda3/envs/rl_biophi/bin/biophi oasis pilot.fa --output pilot.xlsx --oasis-db /home/boltzmann10/.sci/cache/scratch/OASis_9mers_v1.db --min-percent-subjects 10 --summary 2>&1 | tail -25;
echo "=== outputs ==="; ls -la {run}/evaluation/native/humanness/pilot/;
"""
out = terminal(cmd, timeout=300)
print(out["output"][:6000])
