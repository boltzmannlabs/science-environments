import urllib.request
for u in ['http://cssb.biology.gatech.edu/iAlign/','https://cssb.biology.gatech.edu/iAlign/','http://cssb.biology.gatech.edu/iAlign/download.html']:
    try:
        r=urllib.request.urlopen(u,timeout=20)
        print(u, r.status, r.geturl(), r.headers.get('content-type'))
        print(r.read(300).decode('utf-8','ignore'))
    except Exception as e: print(u, type(e).__name__, e)
