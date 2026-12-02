import json, os, time, urllib.request, urllib.error
key=""
for line in open(os.path.expanduser("~/.sci/.env")):
    if line.startswith("BOLTZMANN_API_KEY"): key=line.split("=",1)[1].strip().strip('"')
def check(doc,job):
    body=json.dumps({"docId":doc,"job_name":job}).encode()
    req=urllib.request.Request("https://nodeapis.boltzmann.co/api/result",data=body,method="GET",headers={"Content-Type":"application/json","Authorization":f"Bearer {key}"})
    try:
        with urllib.request.urlopen(req,timeout=60) as r: return r.status,r.read().decode()
    except urllib.error.HTTPError as e: return e.code,e.read().decode()
# Poll Antibody_Prediction and epitope_abgen
start=time.time()
for i in range(20):
    st1,d1=check("6af36e74d982f81aac5b4ec8","Antibody_Prediction")
    st2,d2=check("6af33484b2d9f21f0dc8d50e","epitope_abgen")
    print(f"[{i}] t={time.time()-start:.0f}s Antibody_Prediction:{d1[:50]} epitope_abgen:{d2[:50]}")
    if st1==200 and "No Output" not in d1:
        open("antibody_pred_result.json","w").write(d1); print("SAVED antibody_pred")
    if st2==200 and "No Output" not in d2:
        open("epitope_abgen_result.json","w").write(d2); print("SAVED epitope_abgen")
    if (st1==200 and "No Output" not in d1) and (st2==200 and "No Output" not in d2): break
    time.sleep(30)
