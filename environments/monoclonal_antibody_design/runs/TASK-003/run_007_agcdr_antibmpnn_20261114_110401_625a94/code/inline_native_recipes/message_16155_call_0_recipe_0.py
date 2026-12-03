import re
t = open('moesm1.txt').read()
# find the table region around 'Anti-FluA-H093'
start = t.find('Anti-FluA-H093')
seg = t[start-500:start+6000]
print(seg)
