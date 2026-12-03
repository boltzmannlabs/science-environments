import json, os, glob
E="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/results/task_009_trem2_scfv_design"
# inspect one raw boltz2 result JSON structure
for p in [E+"/run_002_igdesign_local/raw/cand067_v3_boltz2_result.json",
          E+"/run_001_antibmpnn_matched/raw/cand10_v2_boltz2_result.json",
          E+"/run_004_epitope_abgen_local/raw/boltz2_native_confidence_summary.json"]:
    print("="*20,os.path.basename(p))
    if os.path.exists(p):
        s=open(p).read()
        print(s[:1600])
    else: print("MISSING")
