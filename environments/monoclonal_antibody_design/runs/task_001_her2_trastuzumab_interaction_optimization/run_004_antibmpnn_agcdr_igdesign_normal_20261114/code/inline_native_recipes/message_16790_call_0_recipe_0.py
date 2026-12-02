from sci_tools import terminal
# Use the NodeAPI result endpoint with the profile key (per memory note) in ONE process: fetch fresh link + download
r = terminal("python3 - <<'EOF'\nimport json, urllib.request, os\nkey = [l.split('=',1)[1].strip() for l in open('/home/boltzmann10/.sci/profiles/monoclonal_antibody_design_tools/.env') if l.startswith('BOLTZ')]\nprint('env keys found:', len(key))\nEOF", timeout=60)
print(r["output"])