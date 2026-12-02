import urllib.request
u='https://mmseqs.com/foldseek/foldseek-linux-avx2.tar.gz'
try:
 r=urllib.request.urlopen(u,timeout=30); print(r.status,r.headers.get('content-length'),r.headers.get('content-type'))
except Exception as e: print(type(e).__name__,e)
