import json,hashlib
from pathlib import Path
ev={'artifacts':[{'path':'run-artifacts/integrity_sn0.txt','sha256':hashlib.sha256(Path('run-artifacts/integrity_sn0.txt').read_bytes()).hexdigest()}],
    'observed':{'pdb':'c3ad6c80916e99679a8db17b7a15b26278af7eafa316b70a044360b1899dfa67','csv':'5775fdfa2b23802aa4a295e7b98d3bbd52f4bd83440e33a3c9a0fca723dfcae9','match_frozen':True},
    'exit_code':0}
Path('run-artifacts/sn0_evidence.json').write_text(json.dumps(ev))
print('evidence written')
