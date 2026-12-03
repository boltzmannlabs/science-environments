from sci_tools import terminal
out = terminal("""BASE=/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design
T=$BASE/src/task_017_tnfrsf9_igdesign_cdr_redesign
echo '=== checkpoints ==='; ls -la /home/boltzmann10/agent_sci_boltpro_errors_tools/igdesign/ckpts/ | awk '{print $5, $9}'
echo '=== env ==='; ls $BASE/../.. 2>/dev/null >/dev/null; /home/boltzmann10/anaconda3/envs/igdesign/bin/python -c 'import torch; print("torch", torch.__version__, "cuda", torch.cuda.is_available())' 2>&1 | tail -1
echo '=== configs ==='; ls $T/runs/20261112_tnfrsf9_igdesign_reconstruction/configs/
echo '=== wrapper patch check ==='; grep -n 'map_location' $T/code/run_igdesign_mmap.py
echo '=== inputs ==='; ls $T/runs/20261112_tnfrsf9_igdesign_reconstruction/inputs/
echo '=== GPU/RAM ==='; nvidia-smi --query-gpu=memory.used --format=csv,noheader; free -g | head -2
echo '=== old output ==='; ls $T/runs/20261112_tnfrsf9_igdesign_reconstruction/hcdr3_only_results.csv 2>/dev/null || echo 'none'""")
print(out["output"][:2500])
