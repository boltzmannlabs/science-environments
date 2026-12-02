from sci_tools import terminal
cmd='''python3 - <<'PY'
import urllib.request
url='https://www.nature.com/articles/s41467-025-67361-9.pdf'
out='/home/boltzmann10/.sci/cache/scratch/tfold_task003/tfold_paper.pdf'
urllib.request.urlretrieve(url,out)
print(out)
PY
pdftotext -layout /home/boltzmann10/.sci/cache/scratch/tfold_task003/tfold_paper.pdf /home/boltzmann10/.sci/cache/scratch/tfold_task003/tfold_paper.txt
'''
r=terminal(cmd,timeout=180); print(r['output'])