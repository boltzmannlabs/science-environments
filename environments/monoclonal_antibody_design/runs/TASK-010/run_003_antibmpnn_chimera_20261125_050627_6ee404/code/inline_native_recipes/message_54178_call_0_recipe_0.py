from sci_tools import terminal
r = terminal("""
echo '=== colabfold MSA server reachability ==='
timeout 20 curl -s -o /dev/null -w 'HTTP %{http_code} in %{time_total}s\\n' https://api.colabfold.com/ 2>&1 | head -3
echo '=== DNS ==='
getent hosts api.colabfold.com | head -2 || echo no-dns
""", timeout=40)
print(r["output"][:2000])
