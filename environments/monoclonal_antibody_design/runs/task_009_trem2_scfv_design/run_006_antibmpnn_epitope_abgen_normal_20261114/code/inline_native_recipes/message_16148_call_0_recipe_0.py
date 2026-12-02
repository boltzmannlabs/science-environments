import re
html = open('ggs.html', encoding='utf-8', errors='replace').read()
# find the long AA sequence with surrounding context
m = re.search(r'SMEVQLLESGGGLVSPGGSLRLSCAASGFTFSYYYMGWVRQAPGKGLEWVSGISPSSGYTYYADSVKGRFTISRDNSKNT[A-Z]+', html)
seq = m.group(0)
print("full scFv len:", len(seq))
print(seq)
# context around the sequence
i = m.start()
print("=== context before/after ===")
print(html[max(0,i-400):i].replace('\n',' ')[-400:])
print(">>>SEQ<<<")
print(html[i+len(seq):i+len(seq)+300].replace('\n',' ')[:300])
