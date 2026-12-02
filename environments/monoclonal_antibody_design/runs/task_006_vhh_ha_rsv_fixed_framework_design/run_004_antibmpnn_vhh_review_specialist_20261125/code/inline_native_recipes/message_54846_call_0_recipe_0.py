from sci_tools import terminal
cmd = """
echo "=== BioPhi source oasis CLI ===";
find /home/boltzmann10/NAGAJYOTHI/rl_tools_version2_real/external/BioPhi -path '*oasis*' -name '*.py' | head -5;
sed -n 1,200p /home/boltzmann10/NAGAJYOTHI/rl_tools_version2_real/external/BioPhi/biophi/humanization/cli/oasis.py 2>/dev/null | head -150;
echo "=== humanness.py ===";
sed -n 1,200p /home/boltzmann10/NAGAJYOTHI/rl_tools_version2_real/external/BioPhi/biophi/humanization/methods/humanness.py 2>/dev/null | head -160;
"""
out = terminal(cmd, timeout=120)
print(out["output"][:12000])
