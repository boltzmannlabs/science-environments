import urllib.request,json
u='https://api.github.com/repos/steineggerlab/foldseek/releases/tags/8-ef4e960'
r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'SciAgent'}),timeout=30)
d=json.load(r)
print(d.get('tag_name'), d.get('name'))
for a in d.get('assets',[]): print(a['name'],a['browser_download_url'],a['size'])
