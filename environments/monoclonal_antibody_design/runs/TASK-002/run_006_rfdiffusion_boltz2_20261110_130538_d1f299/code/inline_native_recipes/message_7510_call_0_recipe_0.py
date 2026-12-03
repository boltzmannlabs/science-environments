import json, os, urllib.request
key = os.environ.get("BOLTZMANN_API_KEY", "")
print("env key len:", len(key))
if not key:
    # try profile .env
    for p in [os.path.expanduser("~/.sci/profiles/default/.env"), os.path.expanduser("~/.sci/.env")]:
        if os.path.exists(p):
            for line in open(p):
                if line.startswith("BOLTZMANN_API_KEY"):
                    key = line.split("=",1)[1].strip().strip('"').strip("'")
                    print("key from", p, "len", len(key))
body = json.dumps({"docId": "6af33484b2d9f21f0dc8d50e", "job_name": "epitope_abgen"}).encode()
req = urllib.request.Request("https://nodeapis.boltzmann.co/api/result", data=body, method="GET",
    headers={"Content-Type": "application/json", "Authorization": f"Bearer {key}"})
try:
    with urllib.request.urlopen(req, timeout=60) as r:
        data = r.read().decode()
        print("STATUS:", r.status)
        print(data[:4000])
except Exception as e:
    print("ERROR:", repr(e))
    try:
        print(e.read().decode()[:2000])
    except Exception:
        pass
