from sci_tools import terminal
out = terminal("""dmesg 2>/dev/null | grep -iE 'killed process|out of memory|oom' | tail -10
echo '--- journal ---'
journalctl -k 2>/dev/null | grep -iE 'killed process|oom' | tail -5
echo '--- current mem ---'
free -g | head -2""")
print(out["output"][:2500])
