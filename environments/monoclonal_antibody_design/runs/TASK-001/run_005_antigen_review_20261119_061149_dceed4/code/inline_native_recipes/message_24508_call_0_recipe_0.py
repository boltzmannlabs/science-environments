import re
txt = open('/home/boltzmann10/.sci/cache/spillover/call_-7061272202829627018.txt').read()
# find mentions of credit/balance/quota/account in the contracts
for m in re.finditer(r'(?i)(credit|balance|quota)', txt):
    s = max(0, m.start()-200); e = min(len(txt), m.end()+200)
    print('---', m.group(0))
    print(txt[s:e].replace('\\n',' '))
    print()
print('total mentions:', len(re.findall(r'(?i)credit|balance|quota', txt)))