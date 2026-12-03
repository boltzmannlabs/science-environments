import json
d=json.load(open('tool_catalog.main_session.json'))
tools=d['tools']
names=sorted([t if isinstance(t,str) else t.get('name','?') for t in tools])
print("main_session tools (%d):"%len(names)); [print(' -',n) for n in names]
print()
b=json.load(open('tool_catalog.boltzmann.json'))
print("boltzmann keys:", list(b.keys())[:10])
# find list of tools
def walk(o,path=''):
    if isinstance(o,dict):
        for k,v in o.items():
            if isinstance(v,list) and len(v)>50:
                print('big list at',path+'/'+k,len(v))
            walk(v,path+'/'+k)
walk(b)
