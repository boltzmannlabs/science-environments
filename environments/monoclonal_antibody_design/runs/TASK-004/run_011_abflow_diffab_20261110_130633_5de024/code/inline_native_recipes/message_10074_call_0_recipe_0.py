import urllib.request
for name in ['datasets.zip','checkpoints.zip']:
 u='https://huggingface.co/wenda8759/AbFlow/resolve/main/'+name
 req=urllib.request.Request(u,method='HEAD',headers={'User-Agent':'Sci-Agent'})
 try:
  with urllib.request.urlopen(req,timeout=60) as r: print(name,r.status,r.headers.get('Content-Length'),r.geturl())
 except Exception as e: print(name,type(e).__name__,e)
