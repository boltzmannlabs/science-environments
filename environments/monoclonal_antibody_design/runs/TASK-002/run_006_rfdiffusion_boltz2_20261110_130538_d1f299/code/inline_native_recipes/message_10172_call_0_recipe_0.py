import urllib.request,json
for u in [
 'https://api.github.com/repos/pinder-org/pinder/contents/external/ialign',
 'https://api.github.com/search/repositories?q=ialign+protein+interface',
 'https://api.github.com/search/code?q=ialign.pl'
]:
 try:
  req=urllib.request.Request(u,headers={'User-Agent':'SciAgent'})
  r=urllib.request.urlopen(req,timeout=30); print('\nURL',u,r.status); print(r.read(2000).decode('utf-8','ignore'))
 except Exception as e: print('\nERR',u,e)
