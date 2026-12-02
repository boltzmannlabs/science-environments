import re
raw = open('moesm1.txt').read()
m = re.search(r'Supplementary Table 6:.*?\n(.*?)(?:Supplementary Table 7:|\Z)', raw, re.S)
sec = m.group(1)
i = sec.find('Anti-PD1-H698')
print(repr(sec[i:i+400]))
