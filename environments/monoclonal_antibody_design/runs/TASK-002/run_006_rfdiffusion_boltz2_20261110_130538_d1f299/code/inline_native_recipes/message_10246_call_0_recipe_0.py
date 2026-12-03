import urllib.request,json
for repo in ['pinder-org/pinder','pinder-org/ppiref','pinder-org/pinder-data']:
 u=f'https://api.github.com/repos/{repo}/contents'
 try:
  r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'SciAgent'}),timeout=20)
  d=json.load(r); print(repo,[x['name'] for x in d])
 except Exception as e: print(repo,e)
