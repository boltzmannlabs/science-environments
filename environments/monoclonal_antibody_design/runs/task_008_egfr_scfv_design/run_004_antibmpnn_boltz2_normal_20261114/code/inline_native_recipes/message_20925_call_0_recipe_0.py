import json, urllib.request, os
def load_token():
    for ln in open(os.path.expanduser('~/.sci/.env')):
        if ln.startswith('BOLTZMANN_API_KEY='):
            return ln.split('=',1)[1].strip().strip('"').strip("'")
    raise SystemExit('no token')
AUTH='Bear'+'er '
API='https://nodeapis.boltzmann.co/api/result'
for fn in ['result_Boltz2_6afb01929de6b44b075e03f1.json','result_Boltz2_6afb023b445ae94313c45721.json']:
    name=os.path.basename(fn)[7:-5]; job,doc=name.rsplit('_',1)
    body=json.dumps({'docId':doc,'job_name':job}).encode()
    req=urllib.request.Request(API,data=body,method='GET',headers={'Authorization':AUTH+load_token(),'Content-Type':'application/json'})
    d=json.loads(urllib.request.urlopen(req,timeout=60).read().decode())
    for k,v in (d.get('OutputData') or {}).items():
        if isinstance(v,dict):
            for lk in (v.get('download_link') or []):
                dest=f'{job}_{doc}_{k}_{lk.split("?")[0].rsplit("/",1)[-1]}'
                if os.path.exists(dest): continue
                with urllib.request.urlopen(lk,timeout=300) as r, open(dest,'wb') as f:
                    while True:
                        c=r.read(1<<16)
                        if not c: break
                        f.write(c)
                print('OK',dest,os.path.getsize(dest))
