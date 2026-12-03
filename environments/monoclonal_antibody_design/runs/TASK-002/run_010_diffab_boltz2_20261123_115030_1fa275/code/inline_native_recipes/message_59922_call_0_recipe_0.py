import json
for rid in ['sa-1-b54008b4','sa-2-164c0eab']:
    p='plan/migrations/import_return_%s.json'%rid
    d=json.load(open(p))
    d['findings']=[]  # findings stay on original frozen returns; avoid UNIQUE collision
    d['reaffirms_findings']='existing frozen findings on original return preserved unchanged'
    json.dump(d,open(p,'w'),indent=2)
    print(p,'findings set to 0')
