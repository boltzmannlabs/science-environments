from sci_tools import terminal
# I see - the script checks fixed_positions_jsonl at line 94, but the issue is at line 31
# where it tries to print fixed_positions_dict before it's defined (when position_list is not set).
# This is a bug in the script. Let me just use --position_list instead.
# 
# For G2, the designable positions are 97, 101, 103, 104, 105, 106
# So fixed positions are everything else: 1-96, 98-100, 102, 107-121

g23_fixed = [p for p in range(1, 122) if p not in [97, 101, 103, 104, 105, 106]]
position_list = " ".join(str(p) for p in g23_fixed)

# Run G2 with --position_list
cmd = f"""
cd /home/boltzmann10/feb_work/ProteinMPNN && \
env -u PYTHONPATH -u PYTHONHOME /home/boltzmann10/anaconda3/envs/proteinmpnn/bin/python protein_mpnn_run.py \
  --folder_with_pdbs_path /home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design/run_001_huj3_cdr_fixed_framework_design/02_generation/g2_cdr3_pmpnn \
  --position_list "{position_list}" \
  --path_to_model_weights /home/boltzmann10/agent_sci_boltpro_errors_tools/thermompnn/vanilla_model_weights \
  --model_name v_48_020 \
  --out_folder /home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design/run_001_huj3_cdr_fixed_framework_design/02_generation/g2_cdr3_pmpnn \
  --num_seq_per_target 1000 --batch_size 10 --sampling_temp 0.1 --seed 37
"""
r = terminal(cmd, timeout=600)
print(r["output"][-3000:])
