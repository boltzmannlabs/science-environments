# Diagnose: the path exists — issue is ../src resolves via results/task_014.../../src
p = "/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_014_fxi_igdesign_cdr_redesign/../src/task_014_fxi_igdesign_cdr_redesign/code/run_igdesign.py"
import os
print("exists:", os.path.exists(p))
print("norm:", os.path.normpath(p))
print("exists norm:", os.path.exists(os.path.normpath(p)))