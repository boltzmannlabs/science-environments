from sci_tools import terminal
out = terminal(
 'cd /home/boltzmann10/.sci/workspace/outputs && mkdir -p reference_utomilumab && '
 'unzip -o -q output.zip -d reference_utomilumab && '
 'find reference_utomilumab -type f | head -30 && echo "---" && '
 'find reference_utomilumab -name "*.pdb" | head -10', timeout=60)
print(out["output"])
