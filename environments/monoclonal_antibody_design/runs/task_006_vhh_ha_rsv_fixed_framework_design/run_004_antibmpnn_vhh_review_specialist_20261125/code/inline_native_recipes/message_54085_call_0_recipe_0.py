from sci_tools import terminal, write_file
run = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design/run_001_ppiflow_antibmpnn_boltz2"

# Probe tool versions with plain string concat (no f-string around heredoc)
cmd = """
echo "=== PRODIGY base ===";
/home/boltzmann10/anaconda3/bin/python -c "import prodigy; print(getattr(prodigy,'__version__','?'))" 2>&1 | head -5;
echo "=== PRODIGY help ===";
/home/boltzmann10/anaconda3/bin/prodigy-prot -h 2>&1 | head -30;
echo "=== AGGRESCAN ===";
/home/boltzmann10/anaconda3/envs/aggrescan3d_py27/bin/aggrescan -h 2>&1 | head -28;
"""
out = terminal(cmd, timeout=180)
print(out["output"][:6000])

# Write a chain-summary script to a file and run it
script = '''from Bio.PDB import PDBParser
import glob, os
p=PDBParser(QUIET=True)
run = "__RUN__"
for f in glob.glob(run+'/wfA/generation/HA/nanobody_ha_*.pdb')[:2]+glob.glob(run+'/wfA/generation/RSV_A/nanobody_rsva_*.pdb')[:2]+glob.glob(run+'/wfA/generation/pilot_HA/*.pdb')[:1]:
    s=p.get_structure('x',f)
    ch={c.id:len(list(c.get_residues())) for c in s[0]}
    print(os.path.basename(f), ch)
'''.replace("__RUN__", run)
write_file("/home/boltzmann10/.sci/cache/scratch/chain_summary_t6.py", script)
out = terminal("/home/boltzmann10/anaconda3/bin/python /home/boltzmann10/.sci/cache/scratch/chain_summary_t6.py", timeout=120)
print("=== CHAINS ===")
print(out["output"][:3000])
