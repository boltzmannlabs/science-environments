from sci_tools import terminal
r=terminal("""
echo '=== find_cdrs ==='; sed -n '1,40p' /home/boltzmann10/Dileep_kumar/Rabies/design_setup/tool_repos/diffab/diffab/utils/inference.py
echo '=== MaskSingleCDR ==='; sed -n '1,60p' /home/boltzmann10/Dileep_kumar/Rabies/design_setup/tool_repos/diffab/diffab/utils/transforms/mask.py
""", timeout=30)
print(r["output"][:5000])
