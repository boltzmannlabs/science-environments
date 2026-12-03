from sci_tools import terminal
# Download both candidate PDBs (asymmetric units) from RCSB
out = terminal("""mkdir -p /home/boltzmann10/.sci/cache/scratch/tnfrsf9
cd /home/boltzmann10/.sci/cache/scratch/tnfrsf9
curl -sL -o 6MI2.pdb https://files.rcsb.org/view/6MI2.pdb
curl -sL -o 6A3W.pdb https://files.rcsb.org/view/6A3W.pdb
ls -la
echo '=== 6MI2 chains ==='; grep -c '^ATOM' 6MI2.pdb
awk '/^ATOM/{print $5}' 6MI2.pdb | sort | uniq -c | head
echo '=== 6A3W chains ==='; awk '/^ATOM/{print $5}' 6A3W.pdb | sort | uniq -c | head""")
print(out["output"][:2500])
