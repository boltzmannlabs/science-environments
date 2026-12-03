from pathlib import Path
p=Path('/home/boltzmann10/.sci/cache/spillover/call_NTfW08VC7TxR1m62MewVBlM9.txt')
s=p.read_text()
for term in ['match_message_id', 'approval prompt', 'chain selection', 'boltzmann_upload', 'scientific suitability']:
 print('\nTERM',term)
 start=0
 for _ in range(6):
  i=s.lower().find(term.lower(), start)
  if i<0: break
  print(s[max(0,i-1200):i+4000].replace('\\n','\n'))
  start=i+len(term)
