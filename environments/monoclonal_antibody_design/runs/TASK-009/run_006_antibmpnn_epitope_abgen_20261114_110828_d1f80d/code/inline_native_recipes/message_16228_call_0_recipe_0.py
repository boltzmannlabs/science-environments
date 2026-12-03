import re, json
raw = open('ggs.html', encoding='utf-8', errors='replace').read()
idx = raw.find('evaluations')
tail = raw[idx:]
# in the file, escaped quotes appear as \\" (backslash backslash quote in raw bytes => in python string: \\ \ ")
# Let's check exact byte sequence
p = raw.find('"id"', idx)
print(repr(raw[p-10:p+30]))
