"""CPU-only local alternative to the unresolved remote numbering upload."""
import csv,json,importlib.metadata,os
from pathlib import Path
from abnumber import Chain
from Bio import SeqIO
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'analysis'/'non_md';OUT.mkdir(exist_ok=True)
rows=[];regions={};versions={x:importlib.metadata.version(x) for x in ['abnumber','anarcii','torch']}
for variant,filename in [('parent','parent_sequences.fasta'),('W1','fixed_sequences.fasta')]:
    regions[variant]={}
    for record in SeqIO.parse(ROOT/'inputs'/filename,'fasta'):
        full=str(record.seq);ch=record.id
        c=Chain(full,scheme='kabat',cdr_definition='kabat',name=ch,use_anarcii=True,anarcii_args={'cpu':True,'ncpu':4,'mode':'accuracy'})
        variable=str(c.seq);start=full.find(variable)
        assert start>=0 and full.count(variable)==1
        assert (ch=='H' and c.chain_type=='H') or (ch=='L' and c.chain_type in ['K','L'])
        regmap={str(p):reg for reg,aa in c.regions.items() for p in aa}
        numbered=list(c)
        assert ''.join(aa for p,aa in numbered)==variable
        regs={}
        for offset,(p,aa) in enumerate(numbered,start+1):
            assert full[offset-1]==aa
            reg=regmap[str(p)]
            rows.append({'variant':variant,'chain':ch,'full_polymer_position':offset,'amino_acid':aa,'kabat_position':str(p),'region':reg,'coordinate_resnum':offset})
            regs.setdefault(reg,[]).append(offset)
        regions[variant][ch]={'chain_type':c.chain_type,'variable_start':start+1,'variable_end':start+len(variable),'regions':regs,'CDR_sequences':{'CDR1':c.cdr1_seq,'CDR2':c.cdr2_seq,'CDR3':c.cdr3_seq}}
# Freeze numbering-defined metric masks independently of any trajectory outcome.
for ch in ['H','L']:
    assert regions['parent'][ch]['regions']==regions['W1'][ch]['regions'], 'Edits changed numbering; resolve before comparing'
loop_defs={}
for ch,regs in [('H',['CDR2','CDR3']),('L',['CDR1','CDR2','CDR3'])]:
    for reg in regs:loop_defs[ch+reg]=regions['W1'][ch]['regions'][reg]
framework={ch:sorted(i for reg,ids in regions['W1'][ch]['regions'].items() if reg.startswith('FR') for i in ids) for ch in ['H','L']}
with (OUT/'kabat_residue_numbering.csv').open('w',newline='') as h:
    w=csv.DictWriter(h,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
obj={'status':'LOCAL_NUMBERING_COMPLETED','versions':versions,'device':'CPU','threads':4,'numbering_scheme':'Kabat','CDR_definition':'Kabat','regions':regions,'CDR_RMSD_residues':loop_defs,'alignment_framework_residues':framework,'backbone_atoms':['N','CA','C','O'],'notes':['Numbering covers variable domains only; constant-region sequence positions remain polymer positions.','Alignment uses joint heavy/light variable-domain frameworks, excluding all six CDRs, intersected with atoms observed in the parent reference.','The joint alignment retains inter-domain orientation changes; it is not separate fitting of H and L.','No MD, pKa, affinity or pH preference is calculated.','The remote upload was not repeated.']}
(OUT/'numbering_and_selections.json').write_text(json.dumps(obj,indent=2)+'\n')
print(json.dumps({'status':obj['status'],'versions':versions,'CDR_RMSD_residues':loop_defs,'CDR_sequences':{v:{ch:r['CDR_sequences'] for ch,r in chains.items()} for v,chains in regions.items()}},indent=2))
