from sci_tools import terminal
cmd='''PYTHONPATH=/home/boltzmann10/.sci/cache/scratch/tfold_repo /home/boltzmann10/anaconda3/bin/python /home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/src/task_003_pd1_framework_guided_cdr_design/code/tfold_metric_runner.py screen --data /home/boltzmann10/.sci/cache/scratch/tfold_task003/pilot --output /home/boltzmann10/.sci/cache/scratch/tfold_task003/pilot_screen.jsonl --chunk-size 256 --flush-every 1
'''
r=terminal(cmd,timeout=1800); print(r['output'])