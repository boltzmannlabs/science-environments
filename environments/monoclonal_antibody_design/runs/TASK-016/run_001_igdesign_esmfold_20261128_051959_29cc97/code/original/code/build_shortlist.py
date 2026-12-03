"""Build V-01 validity table, CE scoring, dedup top-5 per scope, native control,
and paired Fv FASTA for structural evaluation. Consumes validated S1 outputs."""
import json, hashlib
from pathlib import Path
import pandas as pd

RUN = Path(__file__).resolve().parent.parent
VH = 'QMQLVESGGGVVQPGRSLRLSCAASGFTFRTYGMHWVRQAPGKGLEWVAVIWYDGSNKHYADSVKGRFTITRDNSKNTLNLQMNSLRAEDTAVYYCARAPQWELVHEAFDIWGQGTMVTVSS'
VL = 'SYVLTQPPSVSVAPGQTARITCGGNNLGSKSVHWYQQKPGQAPVLVVYDDSDRPSWIPERFSGSNSGNTATLTISRGEAGDEADYYCQVWDSSSDHVVFGGGTKLTVL'
CDR_SPAN = {'hcdr1':(25,33),'hcdr2':(50,58),'hcdr3':(96,111)}
NATIVE = {'hcdr1':'GFTFRTYG','hcdr2':'IWYDGSNK','hcdr3':'ARAPQWELVHEAFDI'}

def build_vh(cdrs):
    v=list(VH)
    for cdr,(s,e) in CDR_SPAN.items():
        if cdr in cdrs:
            new=cdrs[cdr]
            assert len(new)==e-s, f'{cdr} length {len(new)} != {e-s}'
            v[s:e]=list(new)
    return ''.join(v)

def load_scope(path,scope):
    df=pd.read_csv(path)
    if 'sampled_seq' in df.columns:
        parts=df['sampled_seq'].str.split('|',expand=True)
        for i,c in enumerate(scope): df[c]=parts[i]
    for c in scope: assert c in df.columns, f'missing {c} in {path}'
    loss=[c for c in df.columns if c.startswith('ce_loss_independent_')]
    df['total_ce']=df[loss].apply(pd.to_numeric,errors='coerce').sum(axis=1)
    return df

def _latest(scope):
    """Find the newest generated sample/AAR pair for a scope from validated stages."""
    import sqlite3, re
    db=sqlite3.connect(RUN/'.execution/ledger.sqlite3')
    best=None
    for sid,state,ev in db.execute("SELECT id,state,evidence FROM stages WHERE state='completed' AND id LIKE ?",('%'+scope+'%',)):
        if state!='completed': continue
        for a in json.loads(ev or '{}').get('artifacts',[]):
            m=re.search(r'(hcdr\d+)_samples_(r\d+)\.csv$',a['path'])
            if m:
                tag=m.group(2); rank=int(tag[1:])
                if best is None or rank>best[0]: best=(rank,tag)
    return best[1] if best else 'r1'

def main():
    rows=[]; all_seqs={}; selected={}
    # native control
    all_seqs['reference']=(VH,VL)
    selected['reference']={'scope':'positive_control','vh':VH,'vl':VL,'cdrs':dict(NATIVE),'total_ce':None}
    aar_files={}
    for scope,tag in [(['hcdr1','hcdr2','hcdr3'],'HCDR123'),(['hcdr3'],'HCDR3')]:
        scope_name='hcdr123' if tag=='HCDR123' else 'hcdr3'
        ver=_latest(scope_name)
        outprefix=f'{scope_name}_samples_{ver}'
        sp=f'{RUN}/raw/{outprefix}.csv'
        df=load_scope(sp,scope)
        aar=json.loads((RUN/f'raw/{scope_name}_aar_{ver}.json').read_text())
        aar_files[tag]=aar
        # V-01: out-of-mask edits impossible by construction; verify frame/VL
        for _,r in df.iterrows():
            cdrs={c:str(r[c]) for c in scope}
            vh=build_vh(cdrs)
            # verify only CDR positions changed
            ok=all(vh[i]==VH[i] for i in range(len(VH)) if not any(s<=i<e for s,e in (CDR_SPAN[c] for c in scope)))
            assert ok, 'out-of-mask edit detected'
            rows.append({'candidate_id':f'{tag.lower()}_idx{int(r.name)}','scope':tag,
                         'total_ce':float(r.total_ce),'n_edits':sum(cdrs[c]!=NATIVE[c] for c in scope),
                         'cdrs':json.dumps(cdrs),'vh':vh,'vl':VL,'valid':True})
        # shortlist top-5 by CE after exact CDR-string dedup
        top=df.sort_values('total_ce').drop_duplicates(subset=scope).head(5)
        seen=set(); picked=[]
        for rank,(_,r) in enumerate(top.iterrows(),1):
            cdrs={c:str(r[c]) for c in scope}
            key=tuple(cdrs.values())
            if key in seen: continue
            seen.add(key)
            cid=f'{tag.lower()}_{rank:02d}'
            vh=build_vh(cdrs)
            all_seqs[cid]=(vh,VL)
            selected[cid]={'scope':tag,'sample_idx':int(r.name),'total_ce':float(r.total_ce),
                           'cdrs':cdrs,'vh':vh,'vl':VL,
                           'aar':{c:aar['per_cdr_distribution'][c]['mean'] for c in scope}}
            picked.append(cid)
        selected[f'{tag}_shortlist']={'members':picked}
    # candidates.csv - all generated
    cand=pd.DataFrame([{k:v for k,v in r.items() if k!='vh' and k!='vl'} for r in rows])
    cand['candidate_hash']=[hashlib.sha256((r['vh']+'|'+r['vl']).encode()).hexdigest()[:16] for r in rows]
    cand.to_csv(RUN/'tslp_results/candidates.csv',index=False)
    # sequences FASTA (paired Fv records)
    fasta_lines=[]
    for cid,(vh,vl) in all_seqs.items():
        scope=selected.get(cid,{}).get('scope','unknown')
        fasta_lines.append(f'>candidate={cid}|scope={scope}|chain=heavy\n{vh}\n')
        fasta_lines.append(f'>candidate={cid}|scope={scope}|chain=light\n{vl}\n')
    (RUN/'inputs/selected_fv_sequences.fasta').write_text(''.join(fasta_lines))
    (RUN/'tslp_results/designed_sequences.fasta').write_text(''.join(fasta_lines))
    import csv as _csv
    with open(RUN/'tslp_results/shortlist_raw.csv','w',newline='') as f:
        w=_csv.writer(f); w.writerow(['candidate_id','scope','total_ce','cdrs'])
        for cid,info in selected.items():
            if '_shortlist' in cid: continue
            w.writerow([cid,info['scope'],info.get('total_ce'),json.dumps(info['cdrs'])])
    (RUN/'inputs/selected_candidates.json').write_text(json.dumps(selected,indent=2))
    (RUN/'inputs/all_aar.json').write_text(json.dumps(aar_files,indent=2))
    print('candidates:',len(rows),'shortlist sequences:',len(all_seqs))

if __name__=='__main__': main()
