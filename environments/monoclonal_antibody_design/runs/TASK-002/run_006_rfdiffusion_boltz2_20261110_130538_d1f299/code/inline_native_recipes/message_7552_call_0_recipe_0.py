import json, os, time, urllib.request, urllib.error
key = ""
for p in [os.path.expanduser("~/.sci/.env")]:
    if os.path.exists(p):
        for line in open(p):
            if line.startswith("BOLTZMANN_API_KEY"):
                key = line.split("=",1)[1].strip().strip('"').strip("'")
def check():
    body = json.dumps({"docId": "6af33484b2d9f21f0dc8d50e", "job_name": "epitope_abgen"}).encode()
    req = urllib.request.Request("https://nodeapis.boltzmann.co/api/result", data=body, method="GET",
        headers={"Content-Type": "application/json", "Authorization": f"Bearer {key}"})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return r.status, r.read().decode()
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode()
    except Exception as e:
        return None, repr(e)
start = time.time()
for i in range(25):
    st, data = check()
    el = time.time()-start
    print(f"[{i}] t={el:.0f}s status={st} {data[:200]}")
    if st == 200 and "No Output" not in data:
        open("epitope_abgen_result.json","w").write(data)
        print("SAVED"); break
    time.sleep(60)
print("done, elapsed", time.time()-start)
