from sci_tools import terminal
r=terminal("""
F=/home/boltzmann10/Dileep_kumar/Rabies/design_setup/tool_repos/diffab/diffab/tools/runner/design_for_pdb.py
sed -n '160,260p' $F
echo '=== find_cdrs / MaskSingleCDR ==='
grep -rn 'def find_cdrs\|class MaskSingleCDR' /home/boltzmann10/Dileep_kumar/Rabies/design_setup/tool_repos/diffab/diffab/ | head -10
""", timeout=30)
print(r["output"][:6000])
