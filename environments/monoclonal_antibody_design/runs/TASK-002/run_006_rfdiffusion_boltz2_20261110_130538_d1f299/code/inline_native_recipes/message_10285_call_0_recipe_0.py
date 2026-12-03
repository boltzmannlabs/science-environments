import urllib.parse,urllib.request,json
for url in ['cssb.biology.gatech.edu/iAlign/*','zhanggroup.org/I-TASSER/*']:
 q=urllib.parse.urlencode({'url':url,'output':'json','filter':'statuscode:200'})
 data=json.loads(urllib.request.urlopen('https://web.archive.org/cdx/search/cdx?'+q,timeout=60).read())
 urls=sorted({row[2] for row in data[1:]})
 print('\n',url,'count',len(urls))
 for x in urls:
  if any(k in x.lower() for k in ['ialign','download','tar','zip','align']): print(x)
