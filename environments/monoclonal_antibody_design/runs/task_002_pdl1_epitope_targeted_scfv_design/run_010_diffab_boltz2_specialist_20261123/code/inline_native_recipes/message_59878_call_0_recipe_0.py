import json, glob
for fn in glob.glob('plan/migrations/migrate_*.json'):
    d=json.load(open(fn))
    d2={'schema_version':'2.0',**d}
    json.dump(d2,open(fn,'w'),indent=2)
    print('patched',fn)
