import os, glob
S0 = "/home/boltzmann10/MONOCLONAL_SUBAGENT/task_005_gal3bp_glycan_aware_interface_refinement/s0_complex"
for f in sorted(os.listdir(S0+"/code")): print(f, os.path.getsize(S0+"/code/"+f))
for f in sorted(os.listdir(S0+"/logs")): print("logs/", f)
print("--- graft scoring header ---")
g = "/home/boltzmann10/MONOCLONAL_SUBAGENT/fresh_mab_campaign_20261120T071458Z/task_005_gal3bp_glycan_aware_interface_refinement/evaluation/local_template_scoring/run_graft_scoring.py"
print(open(g).read()[:3500])