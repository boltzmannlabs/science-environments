from sci_tools import terminal
run = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design/run_001_ppiflow_antibmpnn_boltz2"
cmd = f"""
echo "=== PRODIGY base ===";
/home/boltzmann10/anaconda3/bin/python -c "import prodigy, inspect; print(getattr(prodigy,'__version__','?'))" 2>&1 | head -5;
echo "=== PRODIGY help ===";
/home/boltzmann10/anaconda3/bin/prodigy-prot -h 2>&1 | head -25;
echo "=== AGGRESCAN ===";
/home/boltzmann10/anaconda3/envs/aggrescan3d_py27/bin/aggrescan -h 2>&1 | head -25;
echo "=== PDB chain summary ===";
/home/boltzmann10/anaconda3/bin/python - <<'PY'
from Bio.PDB import PDBParser
import glob, os
p=PDBParser(QUIET=True)
for f in glob.glob('{run}/wfA/generation/HA/nanobody_ha_*.pdb')[:2]+glob.glob('{run}/wfA/generation/RSV_A/nanobody_rsva_*.pdb')[:2]:
    s=p.get_structure('x',f)
    ch={c.id:len(list(c.get_residues())) for c in s[0]}
    print(os.path.basename(f), ch)
PY
"""
out = terminal(cmd, timeout=180)
print(out["output"][:6000])
