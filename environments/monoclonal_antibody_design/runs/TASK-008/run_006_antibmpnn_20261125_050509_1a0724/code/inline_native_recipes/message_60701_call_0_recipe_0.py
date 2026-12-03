from pathlib import Path
import json, csv, hashlib
ENV=Path('/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design')
OUT=Path('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_008_egfr_scfv_design/egfr_results')
rows_all=json.load(open(OUT/'.rows_v2.json'))
e12=json.load(open(OUT/'e12_developability.json'))
ref=rows_all[0]; rows=rows_all[1:]
def wjson(p,o): json.dump(o,open(p,'w'),indent=2)
def sh(p):
    h=hashlib.sha256()
    with open(p,'rb') as f:
        for b in iter(lambda:f.read(65536),b''):h.update(b)
    return h.hexdigest()

# 1) designed_sequences.fasta (corrected reference)
with open(OUT/'designed_sequences.fasta','w') as f:
    for r in rows_all:
        f.write(f">{r['candidate_id']}_VH parent={r['parent']} boundary=1-119\n{r['vh_seq']}\n")
        f.write(f">{r['candidate_id']}_VL parent={r['parent']} boundary=1-107\n{r['vl_seq']}\n")
        f.write(f">{r['candidate_id']}_scFv parent={r['parent']} VH=1-119 linker=120-134 VL=135-241\n{r['scfv_seq']}\n")

# 2) shortlist.csv — eligible nonduplicate; all 6 distinct from reference. Include clashes + E12 columns.
for r in rows:
    r['rank_score']=r['boltz2_iptm']*100+r['cdr_recovery']*10-r['mpnn_score_own_backbone']*5
rows.sort(key=lambda x:-x['rank_score'])
with open(OUT/'shortlist.csv','w') as f:
    w=csv.DictWriter(f,fieldnames=['rank','candidate_id','parent','sample','rank_score','eligible','exclusion_reason','n_mutations','mutations','cdr_recovery','full_recovery','boltz2_iptm','mpnn_score_own_backbone','full_target_heavy_atom_clashes_lt1.5A','e12_new_glycosylation_sequons','e12_new_noncanonical_cysteines','vh_sha12','vl_sha12','scfv_sha12']);w.writeheader()
    for i,r in enumerate(rows,1):
        liab=e12['matched_differences_vs_reference'][r['candidate_id']]
        w.writerow({'rank':i,'candidate_id':r['candidate_id'],'parent':r['parent'],'sample':r['sample'],'rank_score':round(r['rank_score'],4),'eligible':'yes','exclusion_reason':'','n_mutations':r['n_mutations'],'mutations':r['mutations'],'cdr_recovery':r['cdr_recovery'],'full_recovery':r['full_recovery'],'boltz2_iptm':r['boltz2_iptm'],'mpnn_score_own_backbone':r['mpnn_score_own_backbone'],'full_target_heavy_atom_clashes_lt1.5A':r['interface']['full_target_heavy_atom_clash_count_lt1.5A'],'e12_new_glycosylation_sequons':liab['delta_n_glycosylation_sequons'],'e12_new_noncanonical_cysteines':liab['delta_n_noncanonical_cysteines'],'vh_sha12':r['vh_sha12'],'vl_sha12':r['vl_sha12'],'scfv_sha12':r['scfv_sha12']})

# 3) metrics.json — corrected reference, E12 computed, no unavailable E12
metrics_out={
  'metric_definitions':{'boltz2_iptm':'interface pTM 0-1, matched EGFR complex','boltz2_confidence_score':'Boltz2 confidence 0-1','boltz2_complex_plddt':'Boltz2 per-residue confidence 0-100','esmfold_mean_plddt':'ESMFold mean pLDDT 0-100 whole scFv','VH_pLDDT':'ESMFold pLDDT 0-100 VH residues 1-119','VL_pLDDT':'ESMFold pLDDT 0-100 VL residues 135-241','linker_pLDDT':'ESMFold pLDDT 0-100 linker 120-134','mpnn_score_own_backbone':'ProteinMPNN NLL on own ESMFold backbone, lower better','binding_heavy_atom_contact_count_le4A':'heavy-atom pairs <=4A between scFv and EGFR','full_target_heavy_atom_clash_count_lt1.5A':'heavy-atom pairs <1.5A scFv-EGFR','domain_orientation_angle_deg':'VH centroid-linker-VL centroid angle','cdr_recovery':'fraction of editable CDR positions recovered','full_recovery':'fraction of all positions recovered','E12_developability':'matched whole-scFv sequence-liability profile (pI, MW, NXST sequons, noncanonical cysteines)'},
  'structural_scope':{'VH':'scFv residues 1-119','VL':'scFv residues 135-241','linker':'scFv residues 120-134','EGFR':'613-residue construct','contacts':'heavy-atom PDB coordinates from accepted Boltz2 models','plddt':'ESMFold PDB B-factors'},
  'units':{'pLDDT':'0-100','ipTM':'0-1','confidence':'0-1','NLL':'negative log likelihood','distance':'Angstrom','angle':'degrees','pI':'pH','MW':'Da'},
  'provenance':{'reference_sequence_source':'run_002_esmfold_proteinmpnn_evaluation/sequences.fasta::reference_cetuximab_scFv (verified identical to Boltz2/ESMFold reference PDB chain A)','candidate_sequences_source':'run_001_antibmpnn_matched/candidates.csv (each verified identical to its Boltz2 PDB chain A)','e12_source':'egfr_results/e12_developability.json (MAIN execution, same contract as accepted run_001 screening)'},
  'unavailable_endpoints':[],
  'e12_developability':e12,
  'candidates':rows_all}
wjson(OUT/'metrics.json',metrics_out)

# 4) benchmark_comparison.csv — E12 pI/MW now has executed reference+candidate; published ranges remain separate
with open(OUT/'benchmark_comparison.csv','w') as f:
    w=csv.DictWriter(f,fieldnames=['metric','published_min','published_max','published_scope','executed_reference','executed_best_candidate','executed_scope','note']);w.writeheader()
    def b(m,mi,ma,ps,er,eb,es,note):w.writerow({'metric':m,'published_min':mi,'published_max':ma,'published_scope':ps,'executed_reference':er,'executed_best_candidate':eb,'executed_scope':es,'note':note})
    best_plddt=max(rows,key=lambda x:x['esmfold_mean_plddt'])['esmfold_mean_plddt']
    best_mpnn=min(rows,key=lambda x:x['mpnn_score_own_backbone'])['mpnn_score_own_backbone']
    b('Molecular weight (Da)','25714.1494','25929.3209','catalog 21 whole sequence',e12['profiles']['reference']['MW_da'],e12['profiles']['s02']['MW_da'],'this run whole scFv (E12)','executed values outside catalog range; distinct calculation')
    b('Isoelectric point (pH)','4.969796944','7.80791111','catalog 21 whole sequence',e12['profiles']['reference']['pI'],e12['profiles']['s08']['pI'],'this run whole scFv (E12)','executed values; distinct calculation')
    b('ESMFold pLDDT (0-100)','82.39856752','83.71150302','catalog whole structure',ref['esmfold_mean_plddt'],best_plddt,'this run whole scFv','catalog whole-structure range')
    b('ESMFold pLDDT (0-100)','83.75149336','86.74728535','catalog source-annotated domains','n/a','n/a','this run VH/VL domains','catalog domain range; domain values in metrics.json')
    b('ProteinMPNN original-sequence score (NLL)','1.4344','1.4958','catalog sequence on own ESMFold',ref['mpnn_score_own_backbone'],best_mpnn,'this run own-backbone','lower better; matched scope')
    b('ProteinMPNN redesigned-sequence score','0.7567','0.78516','catalog separate redesign','n/a','n/a','not executed','catalog-only separate calculation')
    b('ProteinMPNN sequence recovery (raw)','0.49875','0.52987','catalog redesign calculation','n/a','n/a','not executed','catalog-only')

# 5) reference_comparison.csv — add E12 delta rows
with open(OUT/'reference_comparison.csv','w') as f:
    fields=['candidate_id','scope','metric','reference_value','candidate_value','delta','definition'];w=csv.DictWriter(f,fieldnames=fields);w.writeheader()
    def row(cid,scope,metric,rv,cv,definition):
        w.writerow({'candidate_id':cid,'scope':scope,'metric':metric,'reference_value':rv,'candidate_value':cv,'delta':round(cv-rv,6) if isinstance(rv,(int,float)) and isinstance(cv,(int,float)) else 'n/a','definition':definition})
    for r in rows:
        cid=r['candidate_id']
        row(cid,'matched Boltz2 complex','ipTM',ref['boltz2_iptm'],r['boltz2_iptm'],'interface pTM 0-1')
        row(cid,'matched Boltz2 complex','confidence_score',ref['boltz2_confidence_score'],r['boltz2_confidence_score'],'Boltz2 confidence 0-1')
        row(cid,'matched Boltz2 complex','complex_pLDDT',ref['boltz2_complex_plddt'],r['boltz2_complex_plddt'],'per-residue confidence 0-100')
        row(cid,'matched ESMFold','mean_pLDDT',ref['esmfold_mean_plddt'],r['esmfold_mean_plddt'],'whole scFv 0-100')
        row(cid,'matched ESMFold','VH_pLDDT',ref['esmfold_plddt']['vh'],r['esmfold_plddt']['vh'],'VH 1-119')
        row(cid,'matched ESMFold','VL_pLDDT',ref['esmfold_plddt']['vl'],r['esmfold_plddt']['vl'],'VL 135-241')
        row(cid,'matched ESMFold','linker_pLDDT',ref['esmfold_plddt']['linker'],r['esmfold_plddt']['linker'],'linker 120-134')
        row(cid,'matched own-backbone ProteinMPNN','NLL',ref['mpnn_score_own_backbone'],r['mpnn_score_own_backbone'],'lower better')
        row(cid,'matched Boltz2 interface','binding_heavy_atom_contacts_le4A',ref['interface']['binding_heavy_atom_contact_count_le4A'],r['interface']['binding_heavy_atom_contact_count_le4A'],'heavy atom pairs <=4A')
        row(cid,'matched Boltz2 interface','full_target_heavy_atom_clashes_lt1.5A',ref['interface']['full_target_heavy_atom_clash_count_lt1.5A'],r['interface']['full_target_heavy_atom_clash_count_lt1.5A'],'heavy atom pairs <1.5A')
        rp=e12['profiles'][cid]; refp=e12['profiles']['reference']
        row(cid,'matched E12 developability','pI',refp['pI'],rp['pI'],'whole scFv isoelectric point, pH')
        row(cid,'matched E12 developability','MW_da',refp['MW_da'],rp['MW_da'],'whole scFv molecular weight, Da')
        row(cid,'matched E12 developability','n_glycosylation_sequons_NXST',refp['n_glycosylation_sequons_NXST'],rp['n_glycosylation_sequons_NXST'],'count of N-X-S/T motifs')
        row(cid,'matched E12 developability','n_noncanonical_cysteines',refp['n_noncanonical_cysteines'],rp['n_noncanonical_cysteines'],'count outside canonical [22,95,157,222]')
print('wrote 5 files; now report.md')
for f in six[:5]: print(f,sh(OUT/f)[:16])
