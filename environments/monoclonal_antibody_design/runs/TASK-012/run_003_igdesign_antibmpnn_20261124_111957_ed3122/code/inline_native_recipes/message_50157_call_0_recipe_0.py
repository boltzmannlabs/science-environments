import json,hashlib
from pathlib import Path
def h(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
# SN1 evidence
ev1={'artifacts':[{'path':'run-artifacts/sn1_qualification_v2.json','sha256':h('run-artifacts/sn1_qualification_v2.json')}],
 'outcome':'success','attempt':'70b1a60ab1c6461782131f487655ba67','returncode':0,
 'summary':'IgDesign qualification: n=100 knob mapping = 10 decoding orders x 10 pmpnn x 1 lm (source-derived, assertions passed, matches sibling convention); 5NGV masks re-verified in-chain; ckpt sha256 igdesign 7aa89778..., igmpnn 5ead311d...; RTX 3090 CUDA available.'}
Path('run-artifacts/sn1_v2_evidence.json').write_text(json.dumps(ev1))
# SN3 evidence
outs=['code/aar_v2.py','code/integrity_v2.py','code/scrmsd_v2.py','run-artifacts/harness_selftest_v2.json']
ev3={'artifacts':[{'path':p,'sha256':h(p)} for p in outs],
 'outcome':'success','attempt':'d98462d82229499c84eb92a71f738f6a','returncode':0,
 'summary':'Harness built + selftest passed: AAR native=1.0, single-mut 7/8, VL/framework/length checkers discriminate, scRMSD self-invariance ~1e-15 across all regions (800 framework fit atoms).'}
Path('run-artifacts/sn3_v2_evidence.json').write_text(json.dumps(ev3))
print('evidence written')
