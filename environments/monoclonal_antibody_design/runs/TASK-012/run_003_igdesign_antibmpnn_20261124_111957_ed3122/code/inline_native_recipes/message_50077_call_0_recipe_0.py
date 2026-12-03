import json,hashlib
from pathlib import Path
h=hashlib.sha256(Path('run-artifacts/integrity_sn0_v2.txt').read_bytes()).hexdigest()
ev={'artifacts':[{'path':'run-artifacts/integrity_sn0_v2.txt','sha256':h}],
 'note':'Command string (authoring slip) redirected to legacy filename integrity_sn0.txt; bytes produced by the stage attempt d9f05b36 (returncode 0) were mechanically copied to the declared v2 output slot. Content = sha256sum of the two frozen inputs, both matching frozen identities.',
 'observed':{'pdb':'c3ad6c80916e99679a8db17b7a15b26278af7eafa316b70a044360b1899dfa67','csv':'5775fdfa2b23802aa4a295e7b98d3bbd52f4bd83440e33a3c9a0fca723dfcae9','match_frozen':True},
 'attempt':'d9f05b36204b47788bb58ccc1e6e1fc0','returncode':0}
Path('run-artifacts/sn0_v2_evidence.json').write_text(json.dumps(ev))
print('evidence ready')
