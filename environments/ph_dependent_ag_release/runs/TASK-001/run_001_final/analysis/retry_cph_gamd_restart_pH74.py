"""Retry only the unfinished pH 7.4 deterministic restart canary.
Retain original failures and pH 6 results. This is not production MD.
"""
from pathlib import Path
import hashlib,json,os,shutil,subprocess,sys
R=Path(__file__).resolve().parents[1]
D=R/'software_validation/cph_gamd_restart_retry_pH74'
assert not D.exists(), 'Do not overwrite or silently rerun'
D.mkdir()
original=R/'software_validation/cph_gamd_restart_deterministic'
source=R/'analysis/test_cph_gamd_restart_deterministic.py'
s=source.read_text(); needle="for ph in [6.,7.4]:";assert s.count(needle)==1
s=s.replace('cph_gamd_restart_deterministic','cph_gamd_restart_retry_pH74').replace(needle,'for ph in [7.4]:')
script=D/'driver.py';script.write_text(s)
env=os.environ.copy();env['PYTHONPATH']=str(R/'analysis')+os.pathsep+env.get('PYTHONPATH','')
# Parent calculation uses __file__.parents[1] as run root: use a symlink in
# analysis for a run-local wrapper without modifying the original driver.
link=R/'analysis/test_cph_gamd_restart_retry_pH74_driver.py'
assert not link.exists();link.write_text(s)
record={'purpose':'pH7.4 deterministic identical-input checkpoint retry','source_driver_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'generated_driver_sha256':hashlib.sha256(link.read_bytes()).hexdigest(),'earlier_pH6_report':str(original/'pH6_analysis_verification.json'),'production':False}
(D/'invocation.json').write_text(json.dumps(record,indent=2)+'\n')
with (D/'driver.stdout.log').open('w') as f:p=subprocess.run([sys.executable,str(link)],stdout=f,stderr=subprocess.STDOUT,env=env)
print(json.dumps({'returncode':p.returncode,'log':str(D/'driver.stdout.log'),'verification_exists':(D/'verification.json').exists()},indent=2))
raise SystemExit(p.returncode)
