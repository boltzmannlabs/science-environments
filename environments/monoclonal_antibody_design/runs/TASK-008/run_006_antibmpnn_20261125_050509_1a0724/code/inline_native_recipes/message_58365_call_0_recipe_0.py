from pathlib import Path
import numpy as np, json, csv, hashlib
ENV=Path('/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design')
R1=ENV/'results/task_008_egfr_scfv_design/run_001_antibmpnn_matched'
R2=ENV/'results/task_008_egfr_scfv_design/run_002_esmfold_proteinmpnn_evaluation'
OUT=Path('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_008_egfr_scfv_design/egfr_results')
def rcsv(p): return list(csv.DictReader(open(p)))
def wjson(p,o): json.dump(o,open(p,'w'),indent=2)
c1=rcsv(R1/'candidates.csv'); c2=rcsv(R2/'candidates.csv'); m1=rcsv(R1/'metrics.csv'); m2=rcsv(R2/'metrics.csv')
b1=rcsv(R1/'benchmark_comparison.csv'); b2=rcsv(R2/'benchmark_comparison.csv'); s1=rcsv(R1/'shortlist.csv'); s2=rcsv(R2/'shortlist.csv')
missing=json.load(open(OUT/'missing_endpoint_metrics.json'))
ids=['reference','s02','s06','s08','s14','s15','s18']
# sequences: run1 candidates + run2 reference
seqs={r['candidate_id']:{'vh':r['vh'],'vl':r['vl'],'scfv':r['scfv']} for r in c1}
refsc='QVQLKQSGPGLVQPSQSLSITCTVSGFSLTTYGVHWVRQSPGKGLEWLGVIWWDGNTDYNTPFTSRLSINKDNSKSQVFFKMNSLQSNDTAIYYCARDRYYYDYVFDYWGQGTLVTVSAGGGGSGGGGSGGGGSDILLTQSPVILSVSPGERVSFSCRASQSINNYLAWYQQRTNGSPRLLIKYASQSISGIPSRFSGSGSGTDFTLSINSVESEDIADYYCQQSYTSPFTFGAGTKLELK'
# verify from run2 fasta ref
cur=None; refv=None
for line in open(R2/'sequences.fasta'):
    l=line.strip()
    if l.startswith('>reference_cetuximab_scFv'): cur='ref'; refv=''
    elif cur=='ref': refv+=l
seqs['reference']={'vh':refv[:119],'vl':refv[134:241],'scfv':refv}
# run1 metrics by doc/entity
m1by={r['entity']:r for r in m1}; m2by={r['entity']:r for r in m2}
# candidate hashes
def sha_s(s): return hashlib.sha256(s.encode()).hexdigest()[:12]
# Ranking: eligible = unique, CDR-only edits, no noncanonical cysteines, no NXST, in scope
# Use run1 candidate fields; reference control
rows=[]
for r in c1:
    sid=r['candidate_id'].replace('cet_008_r1_','')
    rows.append({
      'candidate_id':sid,'parent':'reference_cetuximab_scFv','sample':r['sample'],
      'vh_seq':seqs[r['candidate_id']]['vh'],'vl_seq':seqs[r['candidate_id']]['vl'],'scfv_seq':seqs[r['candidate_id']]['scfv'],
      'vh_sha12':sha_s(seqs[r['candidate_id']]['vh']),'vl_sha12':sha_s(seqs[r['candidate_id']]['vl']),'scfv_sha12':r['sha256_12'],
      'n_mutations':r['n_mutations'],'mutations':r['mutations'],'cdr_recovery':r['cdr_recovery'],'full_recovery':r['full_recovery'],
      'antibmpnn_score':r['antibmpnn_score'],'nxst_new':r['nxst_new'],'noncanonical_cys':r['noncanonical_cys'],
      'boltz2_confidence_score':float(m1by['cet_008_r1_'+sid]['confidence_score']),'boltz2_ptm':float(m1by['cet_008_r1_'+sid]['ptm']),'boltz2_iptm':float(m1by['cet_008_r1_'+sid]['iptm']),'boltz2_complex_plddt':float(m1by['cet_008_r1_'+sid]['complex_plddt']),'boltz2_complex_iplddt':float(m1by['cet_008_r1_'+sid]['complex_iplddt']),
      'esmfold_mean_plddt':float(m2by['cet_008_r1_'+sid]['esmfold_mean_plddt']),'mpnn_score_own_backbone':float(m2by['cet_008_r1_'+sid]['mpnn_score_own_backbone']),'pI':r['pI'],'MW_da':r['MW_da'],
      **missing[sid]
    })
refrow={
  'candidate_id':'reference','parent':'self','sample':'reference','vh_seq':seqs['reference']['vh'],'vl_seq':seqs['reference']['vl'],'scfv_seq':seqs['reference']['scfv'],
  'vh_sha12':sha_s(seqs['reference']['vh']),'vl_sha12':sha_s(seqs['reference']['vl']),'scfv_sha12':sha_s(seqs['reference']['scfv']),
  'n_mutations':0,'mutations':'none','cdr_recovery':1.0,'full_recovery':1.0,'antibmpnn_score':None,'nxst_new':'no','noncanonical_cys':'no',
  'boltz2_confidence_score':float(m1by['reference']['confidence_score']),'boltz2_ptm':float(m1by['reference']['ptm']),'boltz2_iptm':float(m1by['reference']['iptm']),'boltz2_complex_plddt':float(m1by['reference']['complex_plddt']),'boltz2_complex_iplddt':float(m1by['reference']['complex_iplddt']),
  'esmfold_mean_plddt':float(m2by['reference']['esmfold_mean_plddt']),'mpnn_score_own_backbone':float(m2by['reference']['mpnn_score_own_backbone']),'pI':None,'MW_da':None,
  **missing['reference']
}
# get ref pI/MW from run2? run2 candidates? m2by reference has n_res etc; pI/MW from run1 cand? reference not in c1. leave None -> derive? keep None with note
allrows=[refrow]+rows
wjson(OUT/'.all_rows.json',allrows)
# designed_sequences.fasta
with open(OUT/'designed_sequences.fasta','w') as f:
    for r in rows+[refrow]:
        f.write(f">{r['candidate_id']}_VH parent={r['parent']} boundary=1-119\n{r['vh_seq']}\n>{r['candidate_id']}_VL parent={r['parent']} boundary=1-107\n{r['vl_seq']}\n>{r['candidate_id']}_scFv parent={r['parent']} VH=1-119 linker=120-134 VL=135-241\n{r['scfv_seq']}\n")
# shortlist: rank by composite: prefer higher iptm, lower mpnn, high cdr_recovery, no liabilities
# Keep all 6 candidates + reference; exclusion_reason empty if eligible else reason
# All selected candidates already screened; mark eligible
def eligible(r):
    if r['candidate_id']=='reference': return 'reference control','no'
    if str(r['noncanonical_cys']).lower() in ('yes','1','true') or str(r['nxst_new']).lower() in ('yes','1','true'): return 'no','sequence liability'
    return 'yes','no'
# ranking score: iptm*100 + cdr_recovery*10 - mpnn*5 (heuristic; document)
for r in rows:
    r['rank_score']=r['boltz2_iptm']*100+r['cdr_recovery']*10-r['mpnn_score_own_backbone']*5
rows.sort(key=lambda x:-x['rank_score'])
with open(OUT/'shortlist.csv','w') as f:
    w=csv.DictWriter(f,fieldnames=['rank','candidate_id','parent','sample','rank_score','eligible','exclusion_reason','n_mutations','mutations','cdr_recovery','full_recovery','boltz2_iptm','mpnn_score_own_backbone','vh_sha12','vl_sha12','scfv_sha12'])
    w.writeheader()
    for i,r in enumerate(rows,1):
        e,ex=eligible(r)
        w.writerow({'rank':i,'candidate_id':r['candidate_id'],'parent':r['parent'],'sample':r['sample'],'rank_score':round(r['rank_score'],4),'eligible':e,'exclusion_reason':ex,'n_mutations':r['n_mutations'],'mutations':r['mutations'],'cdr_recovery':r['cdr_recovery'],'full_recovery':r['full_recovery'],'boltz2_iptm':r['boltz2_iptm'],'mpnn_score_own_backbone':r['mpnn_score_own_backbone'],'vh_sha12':r['vh_sha12'],'vl_sha12':r['vl_sha12'],'scfv_sha12':r['scfv_sha12']})
# reference_comparison.csv matched scores ref vs candidates
with open(OUT/'reference_comparison.csv','w') as f:
    fields=['candidate_id','scope','metric','reference_value','candidate_value','delta','definition']
    w=csv.DictWriter(f,fieldnames=fields); w.writeheader()
    def row(cid,scope,metric,refv,cv,definition):
        w.writerow({'candidate_id':cid,'scope':scope,'metric':metric,'reference_value':refv,'candidate_value':cv,'delta':round(cv-refv,6) if isinstance(refv,(int,float)) and isinstance(cv,(int,float)) else 'n/a','definition':definition})
    for r in rows:
        cid=r['candidate_id']
        row(cid,'matched Boltz2 complex','ipTM',refrow['boltz2_iptm'],r['boltz2_iptm'],'interface pTM 0-1')
        row(cid,'matched Boltz2 complex','confidence_score',refrow['boltz2_confidence_score'],r['boltz2_confidence_score'],'Boltz2 confidence 0-1')
        row(cid,'matched Boltz2 complex','complex_pLDDT',refrow['boltz2_complex_plddt'],r['boltz2_complex_plddt'],'per-residue confidence 0-100')
        row(cid,'matched ESMFold','mean_pLDDT',refrow['esmfold_mean_plddt'],r['esmfold_mean_plddt'],'whole scFv 0-100')
        row(cid,'matched ESMFold','VH_pLDDT',refrow['esmfold_plddt']['vh'],r['esmfold_plddt']['vh'],'VH 1-119')
        row(cid,'matched ESMFold','VL_pLDDT',refrow['esmfold_plddt']['vl'],r['esmfold_plddt']['vl'],'VL 135-241')
        row(cid,'matched ESMFold','linker_pLDDT',refrow['esmfold_plddt']['linker'],r['esmfold_plddt']['linker'],'linker 120-134')
        row(cid,'matched own-backbone ProteinMPNN','NLL',refrow['mpnn_score_own_backbone'],r['mpnn_score_own_backbone'],'lower better')
        row(cid,'matched Boltz2 interface','binding_heavy_atom_contacts_le4A',refrow['interface']['binding_heavy_atom_contact_count_le4A'],r['interface']['binding_heavy_atom_contact_count_le4A'],'heavy atom pairs <=4A')
        row(cid,'matched Boltz2 interface','full_target_heavy_atom_clashes_lt1.5A',refrow['interface']['full_target_heavy_atom_clash_count_lt1.5A'],r['interface']['full_target_heavy_atom_clash_count_lt1.5A'],'heavy atom pairs <1.5A')
# benchmark_comparison.csv published ranges vs executed
with open(OUT/'benchmark_comparison.csv','w') as f:
    w=csv.DictWriter(f,fieldnames=['metric','published_min','published_max','published_scope','executed_reference','executed_best_candidate','executed_scope','note']); w.writeheader()
    def b(m,mi,ma,ps,er,eb,es,note): w.writerow({'metric':m,'published_min':mi,'published_max':ma,'published_scope':ps,'executed_reference':er,'executed_best_candidate':eb,'executed_scope':es,'note':note})
    b('Molecular weight (Da)','25714.1494','25929.3209','catalog 21 whole sequence',None,'n/a (not calculated for this bundle)','n/a','published catalog range')
    b('Isoelectric point (pH)','4.969796944','7.80791111','catalog 21 whole sequence',None,'n/a','n/a','published catalog range')
    b('ESMFold pLDDT (0-100)','82.39856752','83.71150302','catalog whole structure',refrow['esmfold_mean_plddt'],max(rows,key=lambda x:x['esmfold_mean_plddt'])['esmfold_mean_plddt'],'this run whole scFv','catalog whole-structure range')
    b('ESMFold pLDDT (0-100)','83.75149336','86.74728535','catalog source-annotated domains',None,None,'this run VH/VL domains','catalog domain range')
    b('ProteinMPNN original-sequence score (NLL)','1.4344','1.4958','catalog sequence on own ESMFold',refrow['mpnn_score_own_backbone'],min(rows,key=lambda x:x['mpnn_score_own_backbone'])['mpnn_score_own_backbone'],'this run own-backbone','lower better; matched scope')
    b('ProteinMPNN redesigned-sequence score','0.7567','0.78516','catalog separate redesign','n/a','n/a','not executed','catalog-only separate calculation')
    b('ProteinMPNN sequence recovery (raw)','0.49875','0.52987','catalog redesign calculation','n/a','n/a','not executed','catalog-only')
# metrics.json
metrics_out={
  'metric_definitions':{'boltz2_iptm':'interface pTM 0-1, matched EGFR complex','boltz2_confidence_score':'Boltz2 confidence 0-1','boltz2_complex_plddt':'Boltz2 per-residue confidence 0-100','esmfold_mean_plddt':'ESMFold mean pLDDT 0-100 whole scFv','VH_pLDDT':'ESMFold pLDDT 0-100 VH residues 1-119','VL_pLDDT':'ESMFold pLDDT 0-100 VL residues 135-241','linker_pLDDT':'ESMFold pLDDT 0-100 linker 120-134','mpnn_score_own_backbone':'ProteinMPNN NLL on own ESMFold backbone, lower better','binding_heavy_atom_contact_count_le4A':'heavy-atom pairs <=4A between scFv and EGFR','full_target_heavy_atom_clash_count_lt1.5A':'heavy-atom pairs <1.5A scFv-EGFR','domain_orientation_angle_deg':'VH centroid-linker-VL centroid angle','cdr_recovery':'fraction of editable CDR positions recovered','full_recovery':'fraction of all positions recovered'},
  'structural_scope':{'VH':'scFv residues 1-119','VL':'scFv residues 135-241','linker':'scFv residues 120-134','EGFR':'613-residue construct','contacts':'heavy-atom PDB coordinates from accepted Boltz2 models','plddt':'ESMFold PDB B-factors'},
  'units':{'pLDDT':'0-100','ipTM':'0-1','confidence':'0-1','NLL':'negative log likelihood','distance':'Angstrom','angle':'degrees'},
  'unavailable_endpoints':['E12 developability (no verified identical-construct contract)'],
  'candidates':allrows
}
wjson(OUT/'metrics.json',metrics_out)
print('wrote bundle files')
