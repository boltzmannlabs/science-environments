"""Frozen S-01 scRMSD: Kabsch alignment over 230 Fv CA atoms vs 5J13 crystal.
Region CA RMSD: HCDR1 [25,33), HCDR2 [50,58), HCDR3 [96,111), union, whole Fv.
Candidate sequences are matched by their own VH/VL records (mutations expected).
"""
import json
from pathlib import Path
import numpy as np

RUN=Path(__file__).resolve().parent.parent
THREE={'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H',
 'ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W',
 'TYR':'Y','VAL':'V','MSE':'M'}
REG={'hcdr1':(25,33),'hcdr2':(50,58),'hcdr3':(96,111)}
NAT=json.loads((RUN/'inputs/native_cdrs.json').read_text())
VH=NAT['vh_122aa']; VL=NAT['vl_108aa']

def parse_ca(path):
    ch={}
    for line in Path(path).read_text().splitlines():
        if line.startswith('ATOM') and line[12:16].strip()=='CA':
            c=line[21]; rn=THREE.get(line[17:20].strip(),'X')
            xyz=np.array([float(line[30:38]),float(line[38:46]),float(line[46:54])])
            ch.setdefault(c,[]).append((rn,xyz))
    return ch

def find(seqstr,entries):
    s=''.join(e[0] for e in entries)
    i=s.find(seqstr)
    if i<0: return None
    return np.array([e[1] for e in entries[i:i+len(seqstr)]])

def kabsch(P,Q):
    Pc,Qc=P.mean(0),Q.mean(0)
    U,S,Vt=np.linalg.svd((P-Pc).T@(Q-Qc))
    d=np.sign(np.linalg.det(Vt.T@U.T))
    R=Vt.T@np.diag([1,1,d])@U.T
    t=Qc-R@Pc
    fit=(R@P.T).T+t
    return fit,float(np.sqrt(((fit-Q)**2).sum(1).mean()))

def reference_fv():
    ch=parse_ca(RUN/'inputs/5J13.pdb')
    vh=find(VH,ch['C']); vl=find(VL,ch['B'])
    assert vh is not None and vl is not None
    return np.vstack([vh,vl])

def region_rows(fit,ref):
    row={}
    for name,(s,e) in REG.items():
        row[name]=float(np.sqrt(((fit[s:e]-ref[s:e])**2).sum(1).mean()))
    idx=list(range(25,33))+list(range(50,58))+list(range(96,111))
    row['hcdr123']=float(np.sqrt(((fit[idx]-ref[idx])**2).sum(1).mean()))
    return row

def score_predictor(pred):
    ref=reference_fv()
    seqs=json.loads((RUN/'raw/selected_sequences_r1.json').read_text())
    out={}
    for pdb in sorted((RUN/f'raw/structures/{pred}').glob('*.pdb')):
        cid=pdb.stem
        try:
            ch=parse_ca(pdb); pair=seqs[cid]
            vh=vl=None
            for ca,entries in ch.items():
                if vh is None: vh=find(pair['vh'],entries)
                if vl is None: vl=find(pair['vl'],entries)
            if vh is None or vl is None or len(vh)!=122 or len(vl)!=108:
                raise ValueError(f'chain match failed vh={vh is not None}/vl={vl is not None} chains={list(ch)}')
            fit,fv=kabsch(np.vstack([vh,vl]),ref)
            row=region_rows(fit,ref); row['fv']=fv
            out[cid]=row
        except Exception as e:
            out[cid]={'error':str(e)}
    (RUN/f'raw/scrmsd_{pred}_r1.json').write_text(json.dumps(out,indent=2))
    return out

def main():
    allres={}
    for pred in ('esmfold','abb2','abb3','abb3lm'):
        allres[pred]=score_predictor(pred)
    (RUN/'raw/scrmsd_all_r1.json').write_text(json.dumps(allres,indent=2))
    print('scored:',{k:len(v) for k,v in allres.items()})

if __name__=='__main__': main()
