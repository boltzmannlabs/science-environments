import json, csv
import numpy as np
REF = json.loads(open('run_5bv7_abflow/reference/native_5bv7.json').read())
N = REF['heavy_chain_seq'][95:114]
print('native H3:', N)
modes = ['AKDGGYYSSGSYYYYGMDV','AKDGGYYYSGGYYYYGMDV','AKDGGYYYSGSYYYYGMDV','AKDGGYYSSGGYYYYGMDV']
for m in modes:
    ident = [i+1 for i,(a,b) in enumerate(zip(N,m)) if a==b]
    print(f'{m}  identity {len(ident)}/19 = {len(ident)/19:.4f}  at positions {ident}')
# z-scores 1-shot vs published
one = json.load(open('run_5bv7_abflow/gen_1shot/metrics_per_candidate.json'))[0]
pub = {'AAR':(0.4234,0.1334),'CAAR':(0.2824,0.2037),'TMscore':(0.9736,0.0090),'lDDT':(0.8522,0.0216),'RMSD':(8.25,4.55),'DockQ':(0.423,0.161)}
ours = {'AAR':one['AAR H3'],'CAAR':one['CAAR H3'],'TMscore':one['TMscore'],'lDDT':one['LDDT'],'RMSD':one['RMSD(CA) CDRH3'],'DockQ':one['DockQ']}
for k in pub:
    m,s = pub[k]; v = ours[k]
    print(f'{k:9s} ours={v:8.4f} pub={m:7.4f}±{s:6.4f}  z={(v-m)/s:+.2f}')
# contact residue count for CAAR denominator
import sys, os
sys.path.insert(0,'/home/boltzmann10/lcat_task004/AbFlow')
os.chdir('/home/boltzmann10/lcat_task004/AbFlow')
from data.pdb_utils import AgAbComplex
from configs import CONTACT_DIST
gt = AgAbComplex.from_pdb('/home/boltzmann10/lcat_task004/run_5bv7_abflow/reference/native_5bv7.pdb','C','B',['A'])
epi = gt.get_epitope()
cdr = gt.get_cdr('H3')
contacts = []
for i, res in enumerate(cdr):
    c = any(res.dist_to(ag) < CONTACT_DIST for ag,_,_ in epi)
    if c: contacts.append(i+1)
print('native H3 antigen-contact positions (1-based in H3):', contacts, 'count =', len(contacts))
