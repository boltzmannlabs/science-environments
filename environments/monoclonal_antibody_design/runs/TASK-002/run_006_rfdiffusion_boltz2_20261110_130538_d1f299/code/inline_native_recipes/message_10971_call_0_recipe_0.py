from pathlib import Path
p=Path('/home/boltzmann10/.sci/cache/spillover/call_810AEPON6h8ZhwYDNTUakCil.txt')
s=p.read_text()
for term in ['"job_name": "protein', '"job_name": "file', 'pdb', 'toolbox', 'input_field']:
 print('\nTERM',term)
 idx=0; n=0
 while True:
  idx=s.find(term,idx)
  if idx<0 or n>=10: break
  print('---',idx); print(s[max(0,idx-500):idx+1200]); idx+=len(term); n+=1
