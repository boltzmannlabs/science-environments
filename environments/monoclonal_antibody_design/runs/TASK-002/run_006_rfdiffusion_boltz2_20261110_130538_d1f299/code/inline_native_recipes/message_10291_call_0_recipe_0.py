import urllib.request
u='https://web.archive.org/web/20141006020119id_/http://cssb.biology.gatech.edu/iAlign'
text=urllib.request.urlopen(u,timeout=60).read().decode('utf-8','ignore')
print(text[:20000])
