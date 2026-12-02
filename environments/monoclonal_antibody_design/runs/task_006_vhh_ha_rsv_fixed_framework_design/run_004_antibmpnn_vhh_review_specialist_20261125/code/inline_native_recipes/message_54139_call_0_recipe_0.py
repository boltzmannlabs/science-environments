from sci_tools import read_file, terminal

# Read phase handoffs + catalog access references, export script usage, check-complete code
for f in ["references/phase-handoffs.md", "references/catalog-and-access.md"]:
    d = read_file(f"/home/boltzmann10/.sci/skills/monoclonal-main-execution/{f}", limit=400)
    print(f"===== {f} =====")
    print(d["content"][:14000])
    print()

cmd = """
echo "=== disk ==="; df -h /home/boltzmann10 | tail -2;
echo "=== download status ==="; cat /home/boltzmann10/oasis_db_task006/download_status.txt;
echo "=== biophi locations ==="; find /home/boltzmann10/anaconda3/envs -maxdepth 5 -type d -iname 'biophi*' 2>/dev/null | head -20;
echo "=== oas pkl ==="; ls -la /home/boltzmann10/.boltz/mols/OAS.pkl 2>/dev/null;
echo "=== check-complete source ==="; 
"""
out = terminal(cmd, timeout=120)
print(out["output"][:4000])

out = terminal("grep -n 'def check_complete' -A 90 /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py", timeout=60)
print(out["output"][:8000])
