from sci_tools import terminal
run = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design/run_001_ppiflow_antibmpnn_boltz2"
raw = f"{run}/evaluation/native/prodigy"
cmd = f"""
echo "=== antibmpnn_00 HA on_target stdout ===";
cat {raw}/antibmpnn_00__HA__on_target.stdout.txt;
echo "=== stderr ===";
cat {raw}/antibmpnn_00__HA__on_target.stderr.txt;
echo "=== structure head ===";
head -5 {run}/evaluation/structures/assessment/antibmpnn_00_on_HA.pdb;
echo "=== structure chain/residue summary ===";
python3 - <<'PY'
from Bio.PDB import PDBParser
p=PDBParser(QUIET=True)
s=p.get_structure('x','{run}/evaluation/structures/assessment/antibmpnn_00_on_HA.pdb')
for c in s[0]:
    rs=list(c.get_residues())
    print(c.id, len(rs), rs[0].id, rs[-1].id, rs[0].get_resname(), rs[-1].get_resname())
PY
"""
out = terminal(cmd, timeout=60)
print(out["output"][:5000])
