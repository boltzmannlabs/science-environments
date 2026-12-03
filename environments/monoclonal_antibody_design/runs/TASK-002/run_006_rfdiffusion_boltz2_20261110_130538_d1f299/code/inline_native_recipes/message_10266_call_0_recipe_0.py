import urllib.request
urls=[
 'https://web.archive.org/cdx/search/cdx?url=zhanggroup.org/I-TASSER/ialign*%26output=json%26filter=statuscode:200',
 'https://web.archive.org/cdx/search/cdx?url=cssb.biology.gatech.edu/iAlign/*%26output=json%26filter=statuscode:200',
 'https://web.archive.org/cdx/search/cdx?url=zhanggroup.org/I-TASSER/ialign.pl%26output=json%26filter=statuscode:200']
for u in urls:
 try:
  r=urllib.request.urlopen(u,timeout=30); print('\n',u, r.status); print(r.read(5000).decode('utf-8','ignore'))
 except Exception as e: print(e)
