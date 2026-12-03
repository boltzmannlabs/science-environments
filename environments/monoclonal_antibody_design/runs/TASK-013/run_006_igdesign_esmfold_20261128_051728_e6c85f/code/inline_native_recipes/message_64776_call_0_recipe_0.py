from sci_tools import terminal
print(terminal("""
echo '=== task17 hcdr3 yaml ==='; cat /home/boltzmann10/MONOCLONAL_SUBAGENT/task_017_tnfrsf9_igdesign_cdr_redesign/run_001_20261121T065535Z/runs/w2_igdesign_local_h3_v3/hcdr3_only.yaml
echo; echo '=== task17 hcdr123 yaml ==='; cat /home/boltzmann10/MONOCLONAL_SUBAGENT/task_017_tnfrsf9_igdesign_cdr_redesign/run_001_20261121T065535Z/runs/w1_local_h123_v2/hcdr123.yaml
echo; echo '=== task13 prior config.pkl inspection ==='
/home/boltzmann10/anaconda3/envs/igdesign/bin/python -c "import pickle; d=pickle.load(open('/home/boltzmann10/new_agent_scienece_env/antibody_design/results/task_013_c5_igdesign_cdr_redesign/run_002_igdesign_reconstruction/raw/hcdr3_100_config.pkl','rb')); print(type(d)); print({k:v for k,v in d.items() if not isinstance(v,(dict,list))}); [print(k, (list(v.keys()) if isinstance(v,dict) else (len(v),v[:5]))) for k,v in d.items() if isinstance(v,(dict,list))]" 2>&1 | sed -n '1,60p'
""")["output"])
