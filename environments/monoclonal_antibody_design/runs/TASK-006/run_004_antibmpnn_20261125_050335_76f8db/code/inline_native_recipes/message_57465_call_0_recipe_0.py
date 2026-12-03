from sci_tools import terminal
root="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design"
cmd=f"""
echo '=== open/remote jobs in ledger ===';
sqlite3 {root}/.execution/ledger.sqlite3 "SELECT id,stage,state FROM jobs;" 2>/dev/null || echo '(none)';
echo '=== accepted remote jobs from prior sessions (platform receipts) ===';
find {root} -type f \\( -iname '*job*receipt*' -o -iname '*accepted*' -o -iname '*submission*' \\) | head -20;
echo '=== bundle files present ===';
ls {root}/run_001_ppiflow_antibmpnn_boltz2/bundle/;
echo '=== STATE.md status line ===';
head -3 {root}/STATE.md;
echo '=== live GPU/RAM lock holders ===';
fuser {root}/.execution/ledger.sqlite3 2>/dev/null || echo 'no ledger holders';
ls -la /home/boltzmann10/MONOCLONAL_SUBAGENT/shared_*.lock;
"""
out=terminal(cmd,timeout=60)
print(out["output"][:4000])
