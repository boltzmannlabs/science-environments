raw = open('ggs.html', encoding='utf-8', errors='replace').read()
idx = raw.find('evaluations')
print("idx", idx)
print(repr(raw[idx:idx+400]))
