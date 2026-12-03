from sci_tools import terminal
root = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design"
logdir = f"{root}/run_001_ppiflow_antibmpnn_boltz2/logs"
zsrc = "/home/boltzmann10/oasis_db_task006/OASis_9mers_v1.db.gz"
dst = "/home/boltzmann10/.sci/cache/scratch/OASis_9mers_v1.db"
cmd = f"""
mkdir -p {logdir}
screen -S t6_oasis -X quit 2>/dev/null || true
screen -dmS t6_oasis bash -c 'set -e; echo START $(date -u +%FT%TZ); gzip -dc {zsrc} > {dst}; echo DONE $(date -u +%FT%TZ); sha256sum {dst} > {dst}.sha256'
sleep 2
screen -ls | grep t6_oasis || true
echo "attach: screen -r t6_oasis"
"""
out = terminal(cmd, timeout=60)
print(out["output"][:2000])
