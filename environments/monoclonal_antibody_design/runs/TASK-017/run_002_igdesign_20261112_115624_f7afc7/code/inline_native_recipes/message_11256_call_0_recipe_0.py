from sci_tools import terminal

# Look for igdesign repo or Utomilumab CSV anywhere plausible
out = terminal("""find /home/boltzmann10 -maxdepth 4 -iname '*igdesign*' -not -path '*/.git/*' 2>/dev/null | head -40; echo '---'; find /home/boltzmann10 -maxdepth 6 -iname 'Utomilumab*' -not -path '*/.git/*' 2>/dev/null | head -20""")
print(out["output"])
