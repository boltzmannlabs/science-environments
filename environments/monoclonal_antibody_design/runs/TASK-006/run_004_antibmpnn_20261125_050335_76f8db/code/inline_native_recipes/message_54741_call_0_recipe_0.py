from sci_tools import terminal
cmd = """
echo "=== OASis db expansion ===";
ls -la /home/boltzmann10/.sci/cache/scratch/OASis_9mers_v1.db* 2>/dev/null;
screen -ls | grep t6_oasis || echo "screen ended";
echo "=== biophi CLI ===";
ls /home/boltzmann10/anaconda3/envs/rl_biophi/bin/ | grep -i oasis;
echo "=== biophi oasis help ===";
/home/boltzmann10/anaconda3/envs/rl_biophi/bin/biophi oasis -h 2>&1 | head -40;
echo "=== OASis DB schema ===";
/home/boltzmann10/anaconda3/bin/python - <<'PY'
import sqlite3
c=sqlite3.connect('file:/home/boltzmann10/.sci/cache/scratch/OASis_9mers_v1.db?mode=ro',uri=True)
print(c.execute("SELECT name,sql FROM sqlite_master WHERE type='table'").fetchall())
print('count',c.execute('SELECT count(*) FROM peptides').fetchone())
PY
"""
out = terminal(cmd, timeout=300)
print(out["output"][:6000])
