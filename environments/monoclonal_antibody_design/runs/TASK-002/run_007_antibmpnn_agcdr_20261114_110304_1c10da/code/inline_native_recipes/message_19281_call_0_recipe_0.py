import json, csv
ms=json.load(open('raw/metrics_summary.json'))
# inspect structure
for pop, d in ms.items():
    print(pop, '->', {k: (type(v).__name__ if not isinstance(v,(int,float,str)) else v) for k,v in list(d.items())[:8]})
    break
