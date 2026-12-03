import urllib.request,json
u='https://api.github.com/repos/pinder-org/pinder/git/trees/main?recursive=1'
r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'SciAgent'}),timeout=60)
d=json.load(r)
for x in d.get('tree',[]):
 if 'ialign' in x['path'].lower() or 'ppiref' in x['path'].lower(): print(x['path'])
