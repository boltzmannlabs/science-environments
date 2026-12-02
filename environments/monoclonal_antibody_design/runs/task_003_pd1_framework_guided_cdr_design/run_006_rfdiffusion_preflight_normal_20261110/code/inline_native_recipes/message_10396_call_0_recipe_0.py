from sci_tools import terminal
cmd='''set -e
base=/home/boltzmann10/.sci/cache/scratch/tfold_task003/data/test_set/PD-1
sub=/home/boltzmann10/.sci/cache/scratch/tfold_task003/pilot/PD-1
rm -rf /home/boltzmann10/.sci/cache/scratch/tfold_task003/pilot
mkdir -p "$sub/fasta.files"
cp "$base/target.a3m" "$base/target.fasta" "$sub/"
printf 'Lipustobart\\nab_1\\n' > "$sub/prot_ids.txt"
printf 'Lipustobart 1\\nab_1 0\\n' > "$sub/labels.txt"
cp "$base/fasta.files/Lipustobart.fasta" "$base/fasta.files/ab_1.fasta" "$sub/fasta.files/"
PYTHONPATH=/home/boltzmann10/.sci/cache/scratch/tfold_repo /home/boltzmann10/anaconda3/bin/python /home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/src/task_003_pd1_framework_guided_cdr_design/code/tfold_metric_runner.py screen --data "$sub" --output /home/boltzmann10/.sci/cache/scratch/tfold_task003/pilot_screen.jsonl --chunk-size 256 --flush-every 1
'''
r=terminal(cmd,timeout=1800); print(r['output'])