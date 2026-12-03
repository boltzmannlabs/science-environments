from sci_tools import terminal, write_file
run = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design/run_001_ppiflow_antibmpnn_boltz2"

# Prodigy CLI help from struct-filter env
cmd = """
echo "=== prodigy struct-filter version/help ===";
/home/boltzmann10/anaconda3/envs/struct-filter/bin/python -c "import prodigy_prot; print('prodigy_prot', getattr(prodigy_prot,'__version__','?'))" 2>&1 | head -3;
/home/boltzmann10/anaconda3/envs/struct-filter/bin/prodigy -h 2>&1 | head -35;
"""
out = terminal(cmd, timeout=120)
print(out["output"][:4000])

# Count all candidate files
script = '''import glob, os
run = "__RUN__"
for pat in ['wfA/generation/HA/nanobody_ha_*.pdb','wfA/generation/RSV_A/nanobody_rsva_*.pdb','wfA/generation/pilot_HA/*.pdb']:
    fs=sorted(glob.glob(run+'/'+pat))
    print(pat, len(fs), [os.path.basename(x) for x in fs])
'''.replace("__RUN__", run)
write_file("/home/boltzmann10/.sci/cache/scratch/count_t6.py", script)
out = terminal("/home/boltzmann10/anaconda3/bin/python /home/boltzmann10/.sci/cache/scratch/count_t6.py", timeout=60)
print(out["output"])
