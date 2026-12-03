import json
p='execution/S06R/evidence.json'
d=json.load(open(p))
old='29361f5cd0e7cb52e52ba977f559a1dd786586da8684b71ba4737b409279f7245'
new='29361f5cd0e72bacf849e930fc1f00d1ae4e94569f0fd0d805c9bccd029cec9f'
n=0
def walk(o):
    global n
    if isinstance(o,dict):
        for k,v in list(o.items()):
            if isinstance(v,str) and old in v:
                o[k]=v.replace(old,new); n+=1
            else: walk(v)
    elif isinstance(o,list):
        for i,v in enumerate(o):
            if isinstance(v,str) and old in v:
                o[i]=v.replace(old,new); n+=1
            else: walk(v)
walk(d)
json.dump(d,open(p,'w'),indent=2)
print('replaced occurrences:',n)
