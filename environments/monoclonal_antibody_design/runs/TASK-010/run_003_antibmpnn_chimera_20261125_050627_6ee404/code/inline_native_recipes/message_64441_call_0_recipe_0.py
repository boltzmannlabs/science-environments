from sci_tools import terminal
r=terminal("""
F=/home/boltzmann10/Dileep_kumar/Rabies/design_setup/tool_repos/diffab/diffab/tools/runner/design_for_pdb.py
echo "=== file ==="; wc -l $F
grep -n 'num_samples\|batch_size\|seed\|mask\|cdr\|sample' $F | head -50
""", timeout=30)
print(r["output"][:3000])
