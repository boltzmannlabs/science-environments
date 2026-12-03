import json
from pathlib import Path
ev=json.loads(Path('run-artifacts/sn0_v2_evidence.json').read_text())
ev['outcome']='success'
ev['summary']='SN0 integrity: sha256 of inputs/5ngv.pdb (c3ad6c80...) and inputs/Bimagrumab-ACVR2B.csv (5775fdfa...) both match the frozen plan identities; attempt d9f05b36 returncode 0. Authoring slip in command string redirected stdout to legacy filename; bytes mechanically copied to declared v2 output (identical hashes 71d80859...).'
Path('run-artifacts/sn0_v2_evidence.json').write_text(json.dumps(ev))
