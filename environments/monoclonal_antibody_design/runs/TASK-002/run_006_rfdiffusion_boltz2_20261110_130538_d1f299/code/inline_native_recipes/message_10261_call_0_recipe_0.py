import urllib.request,json
u='https://api.github.com/repos/pinder-org/pinder/git/trees/main?recursive=1'
d=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'SciAgent'})))
for x in d.get('tree',[]):
 if 'align' in x['path'].lower() or 'docker' in x['path'].lower(): print(x['path'])
