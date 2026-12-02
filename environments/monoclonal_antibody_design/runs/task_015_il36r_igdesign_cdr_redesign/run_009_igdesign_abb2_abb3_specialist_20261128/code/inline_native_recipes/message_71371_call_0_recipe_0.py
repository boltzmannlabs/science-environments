import json, os
from pathlib import Path
from ImmuneBuilder import ABodyBuilder2
panel=json.load(open('results/il36r_results/raw/boltz2_panel.json'))
ref=panel[0]
print('predicting reference',len(ref['vh']),len(ref['vl']))
ab=ABodyBuilder2()
pred=ab.predict({'H':ref['vh'],'L':ref['vl']})
best=pred.ranking[0]
pred.save_single_unrefined('research/smoke/reference_abb2.pdb',index=best)
print('saved model index',best,'exists',os.path.exists('research/smoke/reference_abb2.pdb'))
