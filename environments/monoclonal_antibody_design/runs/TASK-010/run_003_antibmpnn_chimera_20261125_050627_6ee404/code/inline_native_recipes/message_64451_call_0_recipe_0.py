from sci_tools import terminal
r=terminal("""
echo '=== design_for_pdb PDB parse / cdr_flag ==='
sed -n '95,165p' /home/boltzmann10/Dileep_kumar/Rabies/design_setup/tool_repos/diffab/diffab/tools/runner/design_for_pdb.py
echo '=== parse PDB function ==='
grep -rn 'cdr_flag\|def parse_pdb\|Sabdab\|IMGT' /home/boltzmann10/Dileep_kumar/Rabies/design_setup/tool_repos/diffab/diffab/tools/runner/design_for_pdb.py | head -20
""", timeout=30)
print(r["output"][:5000])
