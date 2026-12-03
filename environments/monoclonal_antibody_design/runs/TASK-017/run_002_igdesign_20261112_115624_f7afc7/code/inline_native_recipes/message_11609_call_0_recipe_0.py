from sci_tools import terminal
out = terminal("""echo '=== swap ==='; swapon --show 2>/dev/null; free -g | grep -i swap
echo '=== top mem procs ==='; ps aux --sort=-%mem 2>/dev/null | head -12 | awk '{printf "%s %s %s %s %s\\n",$1,$2,$4,$6,$11}'""")
print(out["output"][:2500])
