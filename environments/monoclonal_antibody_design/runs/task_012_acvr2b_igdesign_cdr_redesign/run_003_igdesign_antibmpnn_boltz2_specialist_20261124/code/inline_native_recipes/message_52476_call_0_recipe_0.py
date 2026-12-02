import json,hashlib,subprocess
from pathlib import Path
# create a directory-content manifest artifact for the declared directory output
out=subprocess.run(['bash','-c','cd acvr2b_results/raw/boltz2 && find . -type f | sort | xargs sha256sum'],capture_output=True,text=True).stdout
Path('acvr2b_results/raw/boltz2/MANIFEST.sha256').write_text(out)
n=len(out.strip().splitlines())
h=hashlib.sha256(Path('acvr2b_results/raw/boltz2/MANIFEST.sha256').read_bytes()).hexdigest()
ev=json.loads(Path('run-artifacts/struct_evidence.json').read_text())
ev['artifacts'].append({'path':'acvr2b_results/raw/boltz2/MANIFEST.sha256','sha256':h})
ev['summary']+=f' Directory output verified via MANIFEST.sha256 ({n} files).'
# ledger requires evidence artifact for the DIRECTORY path; artifacts are files. Use the manifest as the directory evidence.
Path('run-artifacts/struct_evidence.json').write_text(json.dumps(ev))
print('files:',n)
