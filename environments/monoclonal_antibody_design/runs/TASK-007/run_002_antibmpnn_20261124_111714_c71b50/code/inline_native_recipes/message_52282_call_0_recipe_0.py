import subprocess, os
e = dict(os.environ); e.pop("PYTHONPATH", None); e.pop("PYTHONHOME", None)

# Verify runner arg names before launch (pdb_path vs folder_with_pdbs; fixed_positions; file_ending)
r = subprocess.run("cd /home/boltzmann10/agent_sci_boltpro_errors_tools/antibmpnn && env -u PYTHONPATH -u PYTHONHOME /home/boltzmann10/anaconda3/envs/abmpnn_gpu/bin/python Running_AntiBMPNN_run.py --help 2>&1 | grep -E 'pdb_path|folder_with|chain_id_jsonl|fixed_positions|out_folder|num_seq|sampling_temp|batch_size|seed|file_ending|model_name|path_to_model'", shell=True, capture_output=True, text=True, env=e)
print("ANTIBMPNN:", r.stdout[:1200])

r2 = subprocess.run("cd /home/boltzmann10/feb_work/ProteinMPNN && env -u PYTHONPATH -u PYTHONHOME /home/boltzmann10/anaconda3/envs/proteinmpnn/bin/python protein_mpnn_run.py --help 2>&1 | grep -E 'pdb_path|folder_with|chain_id_jsonl|fixed_positions|out_folder|num_seq|sampling_temp|batch_size|seed|file_ending|model_name|path_to_model'", shell=True, capture_output=True, text=True, env=e)
print("PROTEINMPNN:", r2.stdout[:1200])
