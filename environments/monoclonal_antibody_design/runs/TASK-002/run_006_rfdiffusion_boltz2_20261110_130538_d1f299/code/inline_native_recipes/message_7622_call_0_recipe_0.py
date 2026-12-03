import json, os, time, urllib.request, urllib.error
key = ""
for p in [os.path.expanduser("~/.sci/.env")]:
    if os.path.exists(p):
        for line in open(p):
            if line.startswith("BOLTZMANN_API_KEY"):
                key = line.split("=",1)[1].strip().strip('"').strip("'")
def check(doc, job):
    body = json.dumps({"docId": doc, "job_name": job}).encode()
    req = urllib.request.Request("https://nodeapis.boltzmann.co/api/result", data=body, method="GET",
        headers={"Content-Type": "application/json", "Authorization": f"Bearer {key}"})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return r.status, r.read().decode()
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode()
    except Exception as e:
        return None, repr(e)
jobs = {
  "epitope_abgen": ("6af33484b2d9f21f0dc8d50e", "epitope_abgen"),
  "rfdiffusion_proteinmpnn": ("6af34695d982f81aac5b4c39", "rfdiffusion_proteinmpnn"),
}
start=time.time()
done={}
for i in range(30):
    line=f"[{i}] t={time.time()-start:.0f}s "
    for name,(doc,job) in jobs.items():
        if name in done: line+=f" {name}=DONE"
        else:
            st,data=check(doc,job)
            line+=f" {name}:{data[:60]}"
            if st==200 and "No Output" not in data:
                open(f"{name}_result.json","w").write(data); done[name]=True
    print(line)
    if len(done)==2: break
    time.sleep(60)
print("DONE:", list(done), "elapsed", time.time()-start)
