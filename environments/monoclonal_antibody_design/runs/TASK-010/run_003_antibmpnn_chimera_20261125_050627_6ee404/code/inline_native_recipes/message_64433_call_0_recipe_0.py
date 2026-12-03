from sci_tools import terminal
r=terminal("""
echo '=== design_pdb.py masking logic ==='
grep -n 'mask\|cdr\|H_CDR3\|native\|cdf\|antibody' /home/boltzmann10/Dileep_kumar/Rabies/design_setup/tool_repos/diffab/design_pdb.py | head -40
echo '=== eval repo files ==='
ls /home/boltzmann10/NAGAJYOTHI/audited_benchmarks_20261109/chimera-bench/ | head -20
echo '=== evaluate.py head ==='
head -30 /home/boltzmann10/NAGAJYOTHI/audited_benchmarks_20261109/chimera-bench/evaluate.py 2>&1
""", timeout=30)
print(r["output"][:4000])
