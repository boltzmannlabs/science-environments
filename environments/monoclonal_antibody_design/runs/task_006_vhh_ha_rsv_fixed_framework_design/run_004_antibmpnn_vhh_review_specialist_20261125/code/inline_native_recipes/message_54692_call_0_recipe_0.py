from sci_tools import terminal
run = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design/run_001_ppiflow_antibmpnn_boltz2"
cmd = f"""
echo "=== Aggrescan.error head (for antibmpnn_00) ===";
head -20 {run}/evaluation/native/aggrescan3d/workdir/antibmpnn_00/Aggrescan.error;
echo "=== ASA.error head ===";
head -10 {run}/evaluation/native/aggrescan3d/workdir/antibmpnn_00/ASA.error;
echo "=== check canonical residue names vs atoms mismatch ===";
python3 - <<'PY'
from Bio.PDB import PDBParser
p=PDBParser(QUIET=True)
s=p.get_structure('x','{run}/evaluation/structures/canonical/antibmpnn_00_canonical.pdb')
from collections import defaultdict
mism=defaultdict(set)
for res in s[0]['A']:
    rn=res.get_resname(); atoms=set(a.get_name() for a in res)
    for a in atoms:
        if a in ('CG','CD','CE','ND1','NE2','OG','SD','NH1','CZ','NE','ND2','CD2','CE1','NH2'):
            mism[rn].add(a)
for k,v in list(mism.items())[:10]: print(k,sorted(v))
PY
"""
out = terminal(cmd, timeout=60)
print(out["output"][:4000])
