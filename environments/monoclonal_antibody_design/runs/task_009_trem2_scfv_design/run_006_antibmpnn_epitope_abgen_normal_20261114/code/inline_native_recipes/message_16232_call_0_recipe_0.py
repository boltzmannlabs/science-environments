import re, json
raw = open('ggs.html', encoding='utf-8', errors='replace').read()
# Next.js flight chunks: <script>self.__next_f.push([1,"...json-escaped..."])</script>
chunks = re.findall(r'self\.__next_f\.push\(\[1,(".*?")\]\)</script>', raw, re.S)
print("n chunks:", len(chunks))
flight = []
for c in chunks:
    try:
        flight.append(json.loads(c))  # decode one level of JSON escaping
    except Exception as e:
        print("chunk decode fail", e)
text = "".join(flight)
print("flight len:", len(text))
open('ggs_flight.txt','w').write(text)
i = text.find('"evaluations"')
print("evaluations at:", i)
print(repr(text[i:i+200]))
