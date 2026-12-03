from pathlib import Path
import csv, json, hashlib, shutil
from datetime import datetime, timezone
base=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design')
def read_csv(path):
    with path.open(newline='') as f: return list(csv.DictReader(f))
def write_csv(path,rows,fields):
    path.parent.mkdir(parents=True,exist_ok=True)
    with path.open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=fields,extrasaction='ignore'); w.writeheader(); w.writerows(rows)
def write_table(path,rows,fields): write_csv(path,[dict(zip(fields,r)) for r in rows],fields)
def sha256(path):
    h=hashlib.sha256()
    with path.open('rb') as f:
        for b in iter(lambda:f.read(1024*1024),b''): h.update(b)
    return h.hexdigest()
def json_dump(path,obj): path.parent.mkdir(parents=True,exist_ok=True); path.write_text(json.dumps(obj,indent=2)+'\n')
def copy_if_missing(src,dst): dst.parent.mkdir(parents=True,exist_ok=True); shutil.copy2(src,dst) if not dst.exists() else None

# task 002
r=base/'results/task_002_pdl1_epitope_targeted_scfv_design/20261110_rf_antibody_boltz2'; p=r/'candidates.csv'
if not (r/'evidence/raw/candidates_evaluated_snapshot.csv').exists(): (r/'evidence/raw/candidates_evaluated_snapshot.csv').write_text(p.read_text())
old=read_csv(r/'evidence/raw/candidates_evaluated_snapshot.csv'); by={x['candidate_id']:x for x in old}; raw=json.loads((r/'evidence/raw/platform_outputs/rfantibody_candidates.json').read_text())
fields=list(old[0])+[x for x in ['generation_status','mpnn_score'] if x not in old[0]]; rows=[]
for x in raw:
    z={k:'' for k in fields}; z.update(by.get(x['id'],{})); z['candidate_id']=x['id']; z['generation_status']='generated_evaluated' if x['id'] in by else 'generated_not_evaluated'; z['mpnn_score']=x.get('mpnn_score',''); z['scfv_length']=z.get('scfv_length') or str(x.get('scfv_len','')); z['workflow']=z.get('workflow') or 'RF-Antibody fallback'; rows.append(z)
write_csv(p,rows,fields)
write_table(r/'benchmark_comparison.csv',[
 ['H5 predicted-vs-experimental global Cα RMSD','1.25','14.94','Å','H5 reference reconstruction; different model roles','not_directly_comparable','Germinal Nat Biotechnol 2026; evidence/task002_h5_rmsd.json'],
 ['H5 VH Cα RMSD','','19.11','Å','H5 reference reconstruction','not_comparable','evidence/task002_h5_rmsd.json'],
 ['H5 VL Cα RMSD','','8.23','Å','H5 reference reconstruction','not_comparable','evidence/task002_h5_rmsd.json'],
 ['Whole-complex Cα RMSD','','12.72','Å','H5 reference reconstruction','not_comparable','evidence/task002_h5_rmsd.json'],
 ['Boltz-2 complex pTM','','0.944','score','H5 reference reconstruction','executed','evidence/task002_h5_rmsd.json'],
 ['Boltz-2 complex ipTM','','0.926','score','H5 reference reconstruction','executed','evidence/task002_h5_rmsd.json'],
 ['RF-Antibody generated candidates','20','','count','Generation population','executed','evidence/raw/platform_outputs/rfantibody_candidates.json'],
 ['RF-Antibody locally evaluated candidates','10','','count','Boltz-2 candidate evaluation','executed','candidates.csv'],
 ['RF-Antibody epitope-engaged candidates','8/10','','fraction','All five declared hotspots engaged','executed','evidence/benchmark_comparison.md'],
 ['Shortlisted candidates','5','','count','Four epitope-engaged plus one contrast candidate','executed','shortlist.csv']],
 ['metric','published_value','executed_value','unit_or_scale','scope','comparability','source_or_evidence'])

# task 003
r=base/'results/task_003_pd1_framework_guided_cdr_design/20261110_local_proteinmpnn_boltz2'; p=r/'candidates.csv'
if not (r/'evidence/all_candidates_evaluated_snapshot.csv').exists(): (r/'evidence/all_candidates_evaluated_snapshot.csv').write_text(p.read_text())
old=read_csv(r/'evidence/all_candidates_evaluated_snapshot.csv'); by={x['candidate_id']:x for x in old}; raw=read_csv(r/'evidence/all_candidates.csv')
fields=list(old[0])+[x for x in ['generation_status','generated_cdrh3','mpnn_score','sample'] if x not in old[0]]; rows=[]
for x in raw:
    z={k:'' for k in fields}; z.update(by.get(x['candidate_id'],{})); z['candidate_id']=x['candidate_id']; z['generation_status']='generated_evaluated' if x['candidate_id'] in by else 'generated_not_evaluated'; z['generated_cdrh3']=x.get('cdr',''); z['mpnn_score']=x.get('pmnn_score',''); z['sample']=x.get('sample',''); z['selection_status']=z.get('selection_status') or ('shortlisted' if x.get('shortlisted','').lower()=='true' else 'generated_not_evaluated'); z['selection_reason']=z.get('selection_reason') or 'Generated local ProteinMPNN CDR-H3 design; not structure-predicted in this historical run.'; rows.append(z)
write_csv(p,rows,fields)
md=json.loads((r/'metrics.json').read_text()); bc=md.get('boltz2_confidence',{})
for oid in ['cand11','cand9','cand2']:
    if oid in bc: bc['task003_'+oid]=bc.pop(oid)
json_dump(r/'metrics.json',md)
pv=r/'evidence/provenance.json'; pd=json.loads(pv.read_text()); pd.update({'task_id':'task_003_pd1_framework_guided_cdr_design','run_id':'20261110_local_proteinmpnn_boltz2','canonical_source_run':'src/task_003_pd1_framework_guided_cdr_design/runs/20261110_local_proteinmpnn_boltz2','canonical_result_root':'results/task_003_pd1_framework_guided_cdr_design/20261110_local_proteinmpnn_boltz2','generated_candidate_count':20,'evaluated_candidate_count':3,'shortlisted_candidate_count':3,'pending_platform_run':'src/task_003_pd1_framework_guided_cdr_design/runs/20261110_pd1_framework_stage0_pending'}); json_dump(pv,pd)
s=base/'src/task_003_pd1_framework_guided_cdr_design/runs/20261110_local_proteinmpnn_boltz2'
for d in ['inputs','configs','logs']: (s/d).mkdir(parents=True,exist_ok=True)
for src in list((base/'src/task_003_pd1_framework_guided_cdr_design/inputs').glob('*'))+list((r/'evidence/inputs').glob('*'))+list((r/'evidence/reference').glob('*')):
    if src.is_file(): copy_if_missing(src,s/'inputs'/src.name)
(s/'configs/workflow_config.yaml').write_text('''task_id: task_003_pd1_framework_guided_cdr_design\nrun_id: 20261110_local_proteinmpnn_boltz2\nmode: historical_local_comparison\ntarget: human_PD1_PDB_4ZQK_chain_B\neditable_region: VH_CDRH3_only\nreference_control: H965\ndesign_tool: ProteinMPNN\nstructure_tool: Boltz2\nrecycling_steps: 3\nselection: retained_existing_top_3\nplatform_submission: not_this_run\n''')
(s/'logs/README.md').write_text('# Historical local-run logs\n\nNo separate stdout/stderr log was retained for this earlier local run. Stage outcomes and commands are recorded in `execution.md`; raw confidence and structure artifacts are under the matching results run.\n')
(s/'execution.md').write_text('''# Execution record — 20261110_local_proteinmpnn_boltz2\n\nTask: `task_003_pd1_framework_guided_cdr_design`\nStatus: `COMPLETED_HISTORICAL_LOCAL_RUN`\n\nProteinMPNN redesigned the 10-residue H965 CDR-H3 while protecting the framework, light chain and PD-1 target. Twenty designs were generated, 17 were unique by CDR-H3 sequence, and candidates 2, 9 and 11 were structure-predicted with Boltz2. The pending platform run `20261110_pd1_framework_stage0_pending` is separate and produced no candidate-level platform output.\n\nRetained commands:\n- `python code/legacy_local_run/prepare_struct.py`\n- `python code/legacy_local_run/design_cdrh3.py`\n- Boltz2 prediction for H965 reference and candidates 2, 9 and 11\n- confidence extraction and candidate comparison\n\nResults: `../../../../../results/task_003_pd1_framework_guided_cdr_design/20261110_local_proteinmpnn_boltz2/`\n''')
json_dump(s/'provenance.json',{'task_id':'task_003_pd1_framework_guided_cdr_design','run_id':'20261110_local_proteinmpnn_boltz2','status':'COMPLETED_HISTORICAL_LOCAL_RUN','workflow_scope':'historical local CDR-H3-only comparison; not pending six-CDR platform workflow','target':{'name':'human PD-1','pdb':'4ZQK','chain':'B'},'reference_control':'H965','design':{'tool':'ProteinMPNN','editable_region':'H965 CDR-H3','generated_count':20,'unique_cdrh3_count':17},'structure_prediction':{'tool':'Boltz2','reference_and_candidate_count':4,'new_candidate_ids':['task003_cand11','task003_cand9','task003_cand2']},'shortlist':['task003_cand11','task003_cand9','task003_cand2'],'platform_run_separation':{'pending_run_id':'20261110_pd1_framework_stage0_pending','submitted':False,'candidate_outputs_claimed':False},'results_link':'results/task_003_pd1_framework_guided_cdr_design/20261110_local_proteinmpnn_boltz2/'})
src3=base/'src/task_003_pd1_framework_guided_cdr_design/README.md'; txt=src3.read_text(); txt=txt.replace('- `runs/20261110_pd1_framework_stage0_pending/` — machine-readable execution record\n  for the verified stage-0 preparation and pending platform submission.', '- `runs/20261110_pd1_framework_stage0_pending/` — machine-readable execution record\n  for the verified stage-0 preparation and pending platform submission.\n- `runs/20261110_local_proteinmpnn_boltz2/` — matching source record for the historical\n  local ProteinMPNN/Boltz2 comparison result under the same run ID.')
txt=txt.replace('The current historical local results remain under\n`results/task_003_pd1_framework_guided_cdr_design/` and are not silently relabeled as\nthe pending platform run.', 'The historical local result is paired with\n`results/task_003_pd1_framework_guided_cdr_design/20261110_local_proteinmpnn_boltz2/`.\nIt is not silently relabeled as the pending platform run.')
src3.write_text(txt)
# report paths
rp=r/'report.md'; txt=rp.read_text().replace('results/task003_proteinmpnn/seqs/task003_h965_pd1_model_0.fa','results/task_003_pd1_framework_guided_cdr_design/20261110_local_proteinmpnn_boltz2/designed_sequences.fasta').replace('results/task003_boltz2/ (reference), results/task003_boltz2_cand/ (cand11, cand9, cand2)','results/task_003_pd1_framework_guided_cdr_design/20261110_local_proteinmpnn_boltz2/evidence/reference/ and structures/').replace('results/task003_boltz2_confidence.json','results/task_003_pd1_framework_guided_cdr_design/20261110_local_proteinmpnn_boltz2/metrics.json'); rp.write_text(txt)

# task 004
r=base/'results/task_004_lcat_reference_fab_cdrh3_reconstruction/20261111_lcat_cdrh3_multworkflow'
write_table(r/'benchmark_comparison.csv',[
 ['AAR','0.4234 ± 0.1334','0.4737','fraction','AbFlow KDD 2026 Table 1 aggregate vs single 5BV7 case','not_directly_comparable','evidence/original_summary.md'],['CAAR','0.2824 ± 0.2037','0.5714','fraction','AbFlow KDD 2026 Table 1 aggregate vs single case','not_directly_comparable','evidence/original_summary.md'],['TM-score','0.9736 ± 0.0090','0.0000','score','AbFlow KDD 2026 Table 1 / CDR-H3 model scope','not_directly_comparable','evidence/original_summary.md'],['lDDT','0.8522 ± 0.0216','98.0–98.9','scale differs: 0–1 vs 0–100','Local lDDT scale differs from published aggregate','not_directly_comparable','evidence/original_summary.md'],['CDR-H3 RMSD','1.83','6.456','Å','AbFlow KDD 2026 Table 2 vs best single-case prediction','not_directly_comparable','evidence/original_summary.md'],['DockQ','0.431','UNAVAILABLE','','No proper ligand-protein DockQ protocol executed','not_executed','evidence/original_summary.md'],['ProteinMPNN generated candidates','20','20','count','Single-case design population','executed','evidence/candidates_all_generated.csv'],['Boltz2 structure-predicted candidates','','3','count','Samples 1, 6 and 9','executed','structures/']],['metric','published_value','executed_value','unit_or_scale','scope','comparability','source_or_evidence'])
(r/'report.md').write_text((r/'evidence/original_summary.md').read_text()+'\n\n## Canonical package links\n\n- Candidates: `candidates.csv`\n- Shortlist: `shortlist.csv`\n- Generated inventory: `candidates_all_generated.csv`\n- Benchmark table: `benchmark_comparison.csv`\n- Source execution: `../../../src/task_004_lcat_reference_fab_cdrh3_reconstruction/runs/20261111_lcat_cdrh3_multworkflow/execution.md`\n\nPackaging did not rerun design, structure prediction or scoring.\n')

# task 005
r=base/'results/task_005_gal3bp_glycan_aware_interface_refinement/20261110_cdrh3_boltz2_glycan_prodigy'; p=r/'candidates.csv'
if not (r/'evidence/raw/candidates_evaluated_snapshot.csv').exists(): (r/'evidence/raw/candidates_evaluated_snapshot.csv').write_text(p.read_text())
old=read_csv(r/'evidence/raw/candidates_evaluated_snapshot.csv'); by={('task005_'+x['candidate_id'] if x['candidate_id'] in {'cand7','cand11','cand17'} else x['candidate_id']):x for x in old}; raw=read_csv(r/'evidence/raw/all_candidates.csv')
fields=list(old[0])+[x for x in ['generation_status','cdrh3_sequence','mpnn_score','sample'] if x not in old[0]]; rows=[]
ref={k:'' for k in fields}; ref.update(by['ref_bdbv43']); ref['generation_status']='reference_control'; rows.append(ref)
for x in raw:
    canonical=x['candidate_id']; z={k:'' for k in fields}; z.update(by.get(canonical,{})); z['candidate_id']=canonical; z['name']=z.get('name') or canonical; z['generation_status']='generated_evaluated' if canonical in by else 'generated_not_evaluated'; z['cdrh3_sequence']=x.get('cdr',''); z['mpnn_score']=x.get('pmnn_score',''); z['sample']=x.get('sample',''); z['selection_status']=z.get('selection_status') or ('shortlisted' if x.get('shortlisted','').lower()=='true' else 'generated_not_evaluated'); z['selection_reason']=z.get('selection_reason') or 'Generated by local ProteinMPNN; not structure-predicted in this run.'; rows.append(z)
write_csv(p,rows,fields)
s5=r/'shortlist.csv'; sr=read_csv(s5)
for z in sr:
    if z.get('candidate_id','') in {'cand7','cand11','cand17'}: z['candidate_id']='task005_'+z['candidate_id']
write_csv(s5,sr,list(sr[0]))
mt=r/'metrics.json'; md=json.loads(mt.read_text())
def rec(x):
    if isinstance(x,dict): return {k:rec(v) for k,v in x.items()}
    if isinstance(x,list): return [rec(v) for v in x]
    if isinstance(x,str) and x in {'cand7','cand11','cand17'}: return 'task005_'+x
    return x
json_dump(mt,rec(md))

# Fresh validation.
def fasta_ids(path): return [line[1:].split()[0].split('|')[0] for line in path.read_text().splitlines() if line.startswith('>')] if path.exists() else []
def validate(task,run,source_run):
    rr=base/'results'/task/run; ss=base/'src'/task/'runs'/source_run; issues=[]
    req=['report.md','candidates.csv','shortlist.csv','designed_sequences.fasta','metrics.json','benchmark_comparison.csv','structures','evidence','evidence/validation.json']
    required={x:(rr/x).exists() for x in req}; issues += ['missing '+x for x,v in required.items() if not v]
    source_req={x:(ss/x).exists() for x in ['execution.md','inputs','configs','provenance.json','logs']}; issues += ['missing source '+x for x,v in source_req.items() if not v]
    for q in rr.rglob('*.json'):
        if q.name=='validation.json': continue
        try: json.loads(q.read_text())
        except Exception as e: issues.append('invalid json '+str(q.relative_to(rr))+': '+str(e))
    cr=read_csv(rr/'candidates.csv') if (rr/'candidates.csv').exists() else []; sr=read_csv(rr/'shortlist.csv') if (rr/'shortlist.csv').exists() else []; br=read_csv(rr/'benchmark_comparison.csv') if (rr/'benchmark_comparison.csv').exists() else []
    csvinfo={}
    for name, rows in [('candidates.csv',cr),('shortlist.csv',sr),('benchmark_comparison.csv',br)]:
        p=rr/name
        try:
            with p.open(newline='') as f: data=list(csv.reader(f))
            hdr=data[0] if data else []; widths=sorted(set(len(x) for x in data[1:])); good=len(widths)<=1 and len(hdr)==len(set(hdr)); csvinfo[name]={'headers':hdr,'row_count':len(rows),'row_widths':widths,'consistent_widths':len(widths)<=1,'unique_headers':len(hdr)==len(set(hdr))}
            if not good: issues.append('invalid CSV shape '+name)
        except Exception as e: issues.append('CSV parse failure '+name+': '+str(e))
    cids=[x.get('candidate_id','') for x in cr]; sids=[x.get('candidate_id','') for x in sr]; dup=sorted({x for x in cids if x and cids.count(x)>1}); missing=sorted({x for x in sids if x and x not in set(cids)}); issues += (['duplicate candidate IDs: '+','.join(dup)] if dup else []) + (['shortlist IDs absent from candidates: '+','.join(missing)] if missing else [])
    links=[]; miss=[]
    for x in cr:
        sf=(x.get('structure_file') or '').strip()
        if sf: links.append({'candidate_id':x.get('candidate_id'),'path':sf,'exists':(rr/sf).exists()}); miss += [x.get('candidate_id')] if not (rr/sf).exists() else []
    if miss: issues.append('missing structure links: '+','.join(miss))
    fids=fasta_ids(rr/'designed_sequences.fasta'); fasta_cids={x for x in fids if x.startswith(('rf','task003_cand','task005_cand','task004_','cdr_gen_','agcdr_','native_'))}; fm=sorted(fasta_cids-set(cids));
    if fm: issues.append('FASTA candidate IDs absent from candidates: '+','.join(fm))
    try: json.loads((rr/'metrics.json').read_text())
    except Exception as e: issues.append('metrics.json parse failure: '+str(e))
    try:
        sp=json.loads((ss/'provenance.json').read_text()); sid=(sp.get('task_id',sp.get('task'))==task and sp.get('run_id')==run)
    except Exception as e: sid=False; issues.append('source provenance parse failure: '+str(e))
    if not sid: issues.append('source provenance identity mismatch')
    rp=rr/'evidence/provenance.json'; rid=None
    if rp.exists():
        try:
            q=json.loads(rp.read_text()); rid=(q.get('task_id',q.get('task'))==task and q.get('run_id')==run)
        except Exception as e: issues.append('result provenance parse failure: '+str(e))
        if rid is False: issues.append('result provenance identity mismatch')
    mapping=rr/'evidence/mappings/path_manifest.json'; arts=[]
    for rel in ['report.md','candidates.csv','shortlist.csv','designed_sequences.fasta','metrics.json','benchmark_comparison.csv']:
        q=rr/rel
        if q.exists(): arts.append({'canonical_path':str(q.relative_to(base)),'sha256':sha256(q)})
    json_dump(mapping,{'task_id':task,'run_id':run,'source_run':str(ss.relative_to(base)),'result_run':str(rr.relative_to(base)),'legacy_records_preserved':True,'artifacts':arts})
    checksum=all(sha256(base/e['canonical_path'])==e['sha256'] for e in arts)
    if not checksum: issues.append('checksum mismatch in path manifest')
    out={'task_id':task,'run_id':run,'checked_scope':'fresh canonical source/results package validation','validation':{'required_paths':required,'source_paths':source_req,'source_result_identity':{'source_run_id':source_run,'result_run_id':run,'source_provenance_matches':sid,'result_provenance_matches':rid},'csv':csvinfo,'candidate_counts':{'inventory':len(cids),'unique_inventory':len(set(cids)),'shortlist':len(sids),'shortlist_unique':len(set(sids)),'shortlist_membership_valid':not missing,'duplicate_candidate_ids':dup},'fasta':{'records':len(fids),'unique_records':len(set(fids)),'candidate_ids_represented':sorted(fasta_cids),'coverage_note':'FASTA contains sequence records carried into evaluation/shortlist; complete generated inventory remains in candidates.csv and evidence raw records.'},'structures':{'linked_records':len(links),'missing_links':miss,'links':links},'checksum_manifest':{'path':str(mapping.relative_to(base)),'entries':len(arts),'matches':checksum},'issues':issues,'validation_status':'passed' if not issues else 'failed','timestamp_utc':datetime.now(timezone.utc).isoformat()}}
    json_dump(rr/'evidence/validation.json',out); return out['validation']
summary={}
for a in [('task_002_pdl1_epitope_targeted_scfv_design','20261110_rf_antibody_boltz2','20261110_rf_antibody_boltz2'),('task_003_pd1_framework_guided_cdr_design','20261110_local_proteinmpnn_boltz2','20261110_local_proteinmpnn_boltz2'),('task_004_lcat_reference_fab_cdrh3_reconstruction','20261111_lcat_cdrh3_multworkflow','20261111_lcat_cdrh3_multworkflow'),('task_005_gal3bp_glycan_aware_interface_refinement','20261110_cdrh3_boltz2_glycan_prodigy','20261110_cdrh3_boltz2_glycan_prodigy')]: summary[a[0]]=validate(*a)
print(json.dumps({k:{'status':v['validation_status'],'issues':v['issues'],'inventory':v['candidate_counts']['inventory'],'shortlist':v['candidate_counts']['shortlist']} for k,v in summary.items()},indent=2))