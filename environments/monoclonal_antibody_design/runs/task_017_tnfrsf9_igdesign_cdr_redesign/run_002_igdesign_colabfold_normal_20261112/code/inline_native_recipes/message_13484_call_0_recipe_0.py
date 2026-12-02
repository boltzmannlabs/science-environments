from sci_tools import terminal
import os
# probe service health via the NodeAPI auth gate (documented in memory)
key = os.environ.get("BOLTZMANN_API_KEY", "")
print("env key present:", bool(key), "len:", len(key))
out = terminal(
    'curl -s -o /dev/null -w "%{http_code}" -m 20 "https://nodeapis.boltzmann.co/api/get-projects?apiToken=$BOLTZMANN_API_KEY"; echo',
    timeout=40)
print("get-projects HTTP:", out["output"])
