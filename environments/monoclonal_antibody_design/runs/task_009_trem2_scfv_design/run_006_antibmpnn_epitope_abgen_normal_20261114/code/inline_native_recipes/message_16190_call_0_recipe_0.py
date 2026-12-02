import re, json
html = open('ggs.html', encoding='utf-8', errors='replace').read()
# The RSC payload is escaped inside a JSON string; locate evaluations key with escaped quotes
idx = html.find('evaluations')
print("first 'evaluations' at", idx)
# show raw bytes around it to understand structure
print(repr(html[idx-20:idx+200]))
