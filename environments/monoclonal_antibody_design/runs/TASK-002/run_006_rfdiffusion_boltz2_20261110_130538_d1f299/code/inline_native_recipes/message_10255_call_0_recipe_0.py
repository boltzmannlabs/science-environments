import urllib.request
u='https://raw.githubusercontent.com/pinder-org/pinder/main/src/pinder-data/pinder/data/qc/ialign.py'
text=urllib.request.urlopen(u,timeout=30).read().decode(); print(text[:20000])
