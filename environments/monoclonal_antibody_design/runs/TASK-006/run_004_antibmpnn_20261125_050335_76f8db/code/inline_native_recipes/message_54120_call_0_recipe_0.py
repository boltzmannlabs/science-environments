from sci_tools import terminal
run = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design/run_001_ppiflow_antibmpnn_boltz2"

cmd = """
echo "=== prodigy HA (structf first) ===";
/home/boltzmann10/anaconda3/envs/struct-filter/bin/prodigy -q """+run+"""/wfA/generation/HA/nanobody_ha_0.pdb --selection A B 2>&1 | tail -5;
echo "=== prodigy RSV (structf first) ===";
/home/boltzmann10/anaconda3/envs/struct-filter/bin/prodigy -q """+run+"""/wfA/generation/RSV_A/nanobody_rsva_0.pdb --selection A T 2>&1 | tail -5;
echo "=== OASis db size/header ===";
ls -la /home/boltzmann10/oasis_db_task006/;
echo "--- gz head ---";
zcat /home/boltzmann10/oasis_db_task006/OASis_9mers_v1.db.gz 2>/dev/null | head -3;
echo "=== OAS provenance notes ===";
find /home/boltzmann10/oasis_db_task006 -type f | sort;
"""
out = terminal(cmd, timeout=180)
print(out["output"][:6000])
