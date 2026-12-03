from sci_tools import write_file, terminal

# Verify Bio version and OASis DB schema approach
cmd = """
/home/boltzmann10/anaconda3/bin/python -c "import Bio; print('biopython', Bio.__version__)"
echo "=== gzip sqlite streaming test via sqlite backup? decompress to disk ==="
echo "--- check free space and zcat speed on first 1MB ---"
time (gzip -dc /home/boltzmann10/oasis_db_task006/OASis_9mers_v1.db.gz 2>/dev/null | head -c 100000 > /dev/null)
"""
out = terminal(cmd, timeout=120)
print(out["output"][:2000])
