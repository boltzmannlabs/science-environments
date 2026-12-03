import urllib.parse,urllib.request,json
for pat in ['cssb.biology.gatech.edu/isscore*','zhanggroup.org/IS-score/*','zhanggroup.org/iAlign/*','zhanggroup.org/iAlign*']:
 q=urllib.parse.urlencode({'url':pat,'output':'json','filter':'statuscode:200'})
 try:
  data=json.loads(urllib.request.urlopen('https://web.archive.org/cdx/search/cdx?'+q,timeout=60).read())
  print('\n',pat,'count',len(data)-1)
  for row in data[1:20]: print(row[2])
 except Exception as e: print(e)
