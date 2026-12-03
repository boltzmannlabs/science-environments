import urllib.request
for q in ['ialign.pl','IS-score','iAlign']:
 u='https://grep.app/api/search?q='+q.replace(' ','%20')
 try:
  r=urllib.request.urlopen(u,timeout=30); print('\nQUERY',q); print(r.read(3000).decode('utf-8','ignore'))
 except Exception as e: print(e)
