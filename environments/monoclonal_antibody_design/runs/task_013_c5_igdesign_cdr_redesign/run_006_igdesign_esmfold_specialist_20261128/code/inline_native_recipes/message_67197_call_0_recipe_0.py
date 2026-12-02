from sci_tools import terminal
print(terminal("""
echo '=== esmfold / boltz2 availability ==='
/home/boltzmann10/anaconda3/bin/python -c "import importlib.util as u; print('esm', u.find_spec('esm')); print('torch', u.find_spec('torch'))" 2>&1 | head -5
ls /home/boltzmann10/anaconda3/envs/ | sed -n '1,40p'
echo '=== which boltz ==='
which boltz; ls /home/boltzmann10/anaconda3/envs/boltz*/bin/boltz 2>/dev/null
echo '=== prior task13 scRMSD analysis config ==='
cat /home/boltzmann10/new_agent_scienece_env/antibody_design/results/task_013_c5_igdesign_cdr_redesign/run_001_antibmpnn_matched/raw/scrmsd_analysis.json | head -60
""")["output"])
