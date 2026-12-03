import urllib.parse,urllib.request,json
for pat in ['cssb.biology.gatech.edu/*','cssb.biology.gatech.edu/*ialign*','cssb.biology.gatech.edu/*IAlign*']:
 q=urllib.parse.urlencode({'url':pat,'output':'json','filter':'statuscode:200','collapse':'urlkey'})
 try:
  d=json.loads(urllib.request.urlopen('https://web.archive.org/cdx/search/cdx?'+q,timeout=60).read())
  print(pat,len(d)-1)
  for row in d[1:]:
   u=row[2]
   if any(x in u.lower() for x in ['ialign','isscore','.tar','.gz','.zip','.pl']): print(u)
 except Exception as e: print(e)
