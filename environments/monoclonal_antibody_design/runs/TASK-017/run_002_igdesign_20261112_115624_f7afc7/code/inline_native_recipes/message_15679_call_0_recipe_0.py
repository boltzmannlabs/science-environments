from sci_tools import terminal
T = "/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/src/task_017_tnfrsf9_igdesign_cdr_redesign"
out = terminal(f"/home/boltzmann10/anaconda3/bin/python {T}/code/compute_scrmsd.py "
  "reference_utomilumab hcdr3_only_rank1 hcdr3_only_rank2 hcdr3_only_rank3 hcdr3_only_rank4 hcdr3_only_rank5 "
  "hcdr123_rank21 hcdr123_rank22 hcdr123_rank23 hcdr123_rank24 hcdr123_rank25 > /home/boltzmann10/.sci/cache/scratch/tnfrsf9/scrmsd_all.json 2>&1; "
  "head -c 3000 /home/boltzmann10/.sci/cache/scratch/tnfrsf9/scrmsd_all.json", timeout=180)
print(out["output"])
