from pathlib import Path
p=Path('/home/boltzmann10/.sci/cache/spillover/call_IooDm8fIh2adBL2An9xvg1Cj.txt')
s=p.read_text()
for term in ['partial validation','approval','allow_partial_validation','rfdiffusion_proteinmpnn','PENDING_PLATFORM_APPROVAL']:
    print('\nTERM',term)
    start=0
    n=0
    while True:
        i=s.lower().find(term.lower(),start)
        if i<0 or n>=10: break
        print(s[max(0,i-800):i+1800].replace('\\n','\n'))
        start=i+len(term); n+=1