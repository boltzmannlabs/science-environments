import json
text = open('ggs_flight.txt').read()
i = text.find('"evaluations"')
start = text.find('[', i)
depth=0; inStr=False; esc=False; end=-1
for j in range(start, min(start+400000, len(text))):
    ch = text[j]
    if esc: esc=False; continue
    if ch == '\\': esc=True; continue
    if ch == '"': inStr = not inStr; continue
    if inStr: continue
    if ch == '[': depth+=1
    elif ch == ']':
        depth-=1
        if depth==0: end=j; break
blob = text[start:end+1]
print("blob len:", len(blob))
data = json.loads(blob)
print("n evals:", len(data))
json.dump(data, open('ggs_evaluations.json','w'), indent=1)
for e in data:
    m = e.get('metric',{})
    md = e.get('metadata',{})
    print(f"{m.get('slug'):38s} | src={str(md.get('source'))[:22]:22s} | keys={sorted(e.keys())}")
