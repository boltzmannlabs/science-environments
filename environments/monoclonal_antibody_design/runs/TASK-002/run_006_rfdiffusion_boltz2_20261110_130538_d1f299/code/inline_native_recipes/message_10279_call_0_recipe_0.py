import urllib.parse,urllib.request
for url in ['zhanggroup.org/I-TASSER/*','cssb.biology.gatech.edu/iAlign/*','zhanggroup.org/I-TASSER/ialign.pl']:
 q=urllib.parse.urlencode({'url':url,'output':'json','filter':'statuscode:200'})
 u='https://web.archive.org/cdx/search/cdx?'+q
 try:
  r=urllib.request.urlopen(u,timeout=30); data=r.read().decode('utf-8','ignore'); print('\n',url, len(data)); print(data[:2000])
 except Exception as e: print(url,e)
