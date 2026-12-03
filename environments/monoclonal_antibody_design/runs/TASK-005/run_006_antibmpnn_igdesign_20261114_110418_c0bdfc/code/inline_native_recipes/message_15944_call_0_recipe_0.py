import urllib.request
url = "https://repositorio.usp.br/directbitstream/383020dc-ab48-4ab6-9bf9-81898eee73c7/3292201.pdf"
req = urllib.request.Request(url, headers={"User-Agent":"Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36"})
data = urllib.request.urlopen(req, timeout=120).read()
open("/home/boltzmann10/.sci/cache/scratch/gal3bp_paper.pdf","wb").write(data)
print("bytes:", len(data), data[:8])
# try pdftotext
import subprocess
r = subprocess.run(["pdftotext","-layout","/home/boltzmann10/.sci/cache/scratch/gal3bp_paper.pdf","/home/boltzmann10/.sci/cache/scratch/gal3bp_paper.txt"], capture_output=True, text=True)
print("pdftotext rc:", r.returncode, r.stderr[:200])
import os
print("txt exists:", os.path.exists("/home/boltzmann10/.sci/cache/scratch/gal3bp_paper.txt"), os.path.getsize("/home/boltzmann10/.sci/cache/scratch/gal3bp_paper.txt") if os.path.exists("/home/boltzmann10/.sci/cache/scratch/gal3bp_paper.txt") else "")