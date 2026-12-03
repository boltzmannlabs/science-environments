import re, json
raw = open('trem2_target.html', encoding='utf-8', errors='replace').read()
chunks = re.findall(r'self\.__next_f\.push\(\[1,(".*?")\]\)</script>', raw, re.S)
flight = "".join(json.loads(c) for c in chunks)
print("flight len:", len(flight))
open('trem2_target_flight.txt','w').write(flight)
# find target record: name TREM2, sequence, uniprot
i = flight.find('uniprot')
print(repr(flight[max(0,i-300):i+300]) if i>=0 else "no uniprot key")
