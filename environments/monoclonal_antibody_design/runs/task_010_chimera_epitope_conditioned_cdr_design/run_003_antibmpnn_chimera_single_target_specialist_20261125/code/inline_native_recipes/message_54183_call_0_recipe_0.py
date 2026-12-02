from sci_tools import terminal
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design"
BOLTZ="/home/boltzmann10/anaconda3/envs/struct-filter/bin/boltz"
OUT=f"{ROOT}/runs_w2/boltz2_predictions"
# Pilot one complex with msa:empty YAML, foreground bounded pilot (GPU lock held)
r = terminal(f"""
cd {ROOT}
{{
exec 9>/home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock
flock -n 9 && echo LOCK_OK || echo LOCK_HELD
}} 
{BOLTZ} predict {OUT}/2q8b_H_L_A.empty.yaml --model boltz2 --checkpoint ~/.boltz/boltz2_conf.ckpt \\
  --recycling_steps 3 --sampling_steps 200 --diffusion_samples 1 --max_parallel_samples 1 \\
  --seed 42 --out_dir {OUT}/pilot_empty_v1 > {OUT}/pilot_empty_v1.log 2>&1
echo "RC=$?"
tail -20 {OUT}/pilot_empty_v1.log
echo '=== outputs ==='
find {OUT}/pilot_empty_v1 -type f | head -20
""", timeout=900)
print(r["output"][:5000])
