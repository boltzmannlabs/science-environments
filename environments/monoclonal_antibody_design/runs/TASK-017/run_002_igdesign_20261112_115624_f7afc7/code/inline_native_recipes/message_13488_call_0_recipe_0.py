from sci_tools import terminal, read_file, search_files
import glob
# locate profile .env files without printing secrets
hits = glob.glob("/home/boltzmann10/.sci/profiles/*/.env") + glob.glob("/home/boltzmann10/.sci/.env")
print("env files:", hits)
for h in hits:
    txt = open(h).read()
    for line in txt.splitlines():
        if line.startswith("BOLTZMANN") or line.startswith("#"):
            k = line.split("=")[0]
            v = line.split("=",1)[1] if "=" in line else ""
            print(f"{h}: {k} -> len {len(v)}")
# probe health with the key from the profile env, without echoing it
out = terminal(
    'K=$(grep -h "^BOLTZMANN_API_KEY=" /home/boltzmann10/.sci/profiles/*/.env /home/boltzmann10/.sci/.env 2>/dev/null | head -1 | cut -d= -f2-); '
    'if [ -n "$K" ]; then '
    '  echo "key found, len ${#K}"; '
    '  curl -s -o /tmp/probe.json -w "get-projects HTTP %{http_code}\\n" -m 20 "https://nodeapis.boltzmann.co/api/get-projects?apiToken=$K"; '
    '  head -c 300 /tmp/probe.json; echo; '
    'else echo "NO KEY FOUND"; fi', timeout=60)
print(out["output"])
