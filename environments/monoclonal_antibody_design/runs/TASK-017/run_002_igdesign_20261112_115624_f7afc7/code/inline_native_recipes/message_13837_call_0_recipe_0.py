from sci_tools import terminal
T = "/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/src/task_017_tnfrsf9_igdesign_cdr_redesign"
out = terminal(f"/home/boltzmann10/anaconda3/bin/python {T}/code/compute_scrmsd.py reference_utomilumab", timeout=120)
print(out["output"][:2500])
