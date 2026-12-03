from pathlib import Path
import csv, json, hashlib, shutil, re
from datetime import datetime, timezone

base = Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design')

def read_csv(path):
    with path.open(newline='') as f:
        return list(csv.DictReader(f))

def write_csv(path, rows, fieldnames):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('w', newline='') as f:
        w=csv.DictWriter(f, fieldnames=fieldnames, extrasaction='ignore')
        w.writeheader(); w.writerows(rows)

def sha256(path):
    h=hashlib.sha256()
    with path.open('rb') as f:
        for chunk in iter(lambda:f.read(1024*1024), b''): h.update(chunk)
    return h.hexdigest()

def copy_if_missing(src,dst):
    dst.parent.mkdir(parents=True, exist_ok=True)
    if not dst.exists(): shutil.copy2(src,dst)

def json_dump(path,obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, indent=2, sort_keys=False) + '\n')

# 1) Task 002: preserve the evaluated snapshot and normalize all 20 generated records.
t2 = base/'results/task_002_pdl1_epitope_targeted_scfv_design/20261110_rf_antibody_boltz2'
t2c = t2/'candidates.csv'
old = t2c.read_text()
(t2/'evidence/raw/candidates_evaluated_snapshot.csv').write_text(old)
old_rows = read_csv(t2c)
old_by = {r['candidate_id']:r for r in old_rows}
raw2 = json.loads((t2/'evidence/raw/platform_outputs/rfantibody_candidates.json').read_text())
base_fields = list(old_rows[0].keys())
fields = base_fields + [x for x in ['generation_status','mpnn_score'] if x not in base_fields]
rows=[]
for x in raw2:
    cid=x['id']; r={k:'' for k in fields}; r.update(old_by.get(cid,{}))
    r['candidate_id']=cid
    if not r.get('workflow'): r['workflow']='RF-Antibody fallback'
    r['generation_status']='generated_evaluated' if cid in old_by else 'generated_not_evaluated'
    r['mpnn_score']=x.get('mpnn_score','')
    if not r.get('scfv_length'): r['scfv_length']=str(x.get('scfv_len',''))
    rows.append(r)
write_csv(t2c, rows, fields)

# Task 002 benchmark CSV derived from the retained benchmark report.
bench2 = [
 ['H5 predicted-vs-experimental global Cα RMSD','1.25','14.94','Å','H5 reference reconstruction; different model roles','not_directly_comparable','Germinal Nat Biotechnol 2026; evidence/task002_h5_rmsd.json'],
 ['H5 VH Cα RMSD','','19.11','Å','H5 reference reconstruction','not_comparable','evidence/task002_h5_rmsd.json'],
 ['H5 VL Cα RMSD','','8.23','Å','H5 reference reconstruction','not_comparable','evidence/task002_h5_rmsd.json'],
 ['Whole-complex Cα RMSD','','12.72','Å','H5 reference reconstruction','not_comparable','evidence/task002_h5_rmsd.json'],
 ['Boltz-2 complex pTM','','0.944','score','H5 reference reconstruction','executed','evidence/task002_h5_rmsd.json'],
 ['Boltz-2 complex ipTM','','0.926','score','H5 reference reconstruction','executed','evidence/task002_h5_rmsd.json'],
 ['RF-Antibody generated candidates','20','','count','Generation population','executed','evidence/raw/platform_outputs/rfantibody_candidates.json'],
 ['RF-Antibody locally evaluated candidates','10','','count','Boltz-2 candidate evaluation','executed','candidates.csv'],
 ['RF-Antibody epitope-engaged candidates','8/10','','fraction','All five declared hotspots engaged','executed','evidence/benchmark_comparison.md'],
 ['Shortlisted candidates','5','','count','Four epitope-engaged plus one contrast candidate','executed','shortlist.csv'],
]
write_csv(t2/'benchmark_comparison.csv', bench2, ['metric','published_value','executed_value','unit_or_scale','scope','comparability','source_or_evidence'])

# 2) Task 003: normalize the complete 20-design inventory while retaining the 3 evaluated structures.
t3 = base/'results/task_003_pd1_framework_guided_cdr_design/20261110_local_proteinmpnn_boltz2'
t3c=t3/'candidates.csv'
old3=read_csv(t3c); (t3/'evidence/all_candidates_evaluated_snapshot.csv').write_text(t3c.read_text())
old3_by={r['candidate_id']:r for r in old3}
raw3=read_csv(t3/'evidence/all_candidates.csv')
base_fields=list(old3[0].keys())
fields=base_fields+[x for x in ['generation_status','generated_cdrh3','mpnn_score','sample'] if x not in base_fields]
rows=[]
for x in raw3:
    cid=x['candidate_id']; r={k:'' for k in fields}; r.update(old3_by.get(cid,{})); r['candidate_id']=cid
    r['generation_status']='generated_evaluated' if cid in old3_by else 'generated_not_evaluated'
    r['generated_cdrh3']=x.get('cdr',''); r['mpnn_score']=x.get('pmnn_score',''); r['sample']=x.get('sample','')
    if not r.get('selection_status'): r['selection_status']='shortlisted' if x.get('shortlisted','').lower()=='true' else 'generated_not_evaluated'
    if not r.get('selection_reason'): r['selection_reason']='Generated local ProteinMPNN CDR-H3 design; not structure-predicted in this historical run.'
    rows.append(r)
write_csv(t3c, rows, fields)
# Reconcile metrics candidate IDs with canonical table IDs.
mp=t3/'metrics.json'; md=json.loads(mp.read_text())
if isinstance(md.get('boltz2_confidence'),dict):
    bc=md['boltz2_confidence'];
    for oldid in ['cand11','cand9','cand2']:
        if oldid in bc: bc['task003_'+oldid]=bc.pop(oldid)
json_dump(mp,md)
# Ensure result provenance explicitly carries the matching run identity.
prov3=t3/'evidence/provenance.json'; pd=json.loads(prov3.read_text()); pd.update({'task_id':'task_003_pd1_framework_guided_cdr_design','run_id':'20261110_local_proteinmpnn_boltz2','canonical_source_run':'src/task_003_pd1_framework_guided_cdr_design/runs/20261110_local_proteinmpnn_boltz2','canonical_result_root':'results/task_003_pd1_framework_guided_cdr_design/20261110_local_proteinmpnn_boltz2','generated_candidate_count':20,'evaluated_candidate_count':3,'shortlisted_candidate_count':3,'pending_platform_run':'src/task_003_pd1_framework_guided_cdr_design/runs/20261110_pd1_framework_stage0_pending'})
json_dump(prov3,pd)

# Create the matching historical source run without relabeling the pending platform run.
s3=base/'src/task_003_pd1_framework_guided_cdr_design/runs/20261110_local_proteinmpnn_boltz2'
for d in ['inputs','configs','logs']: (s3/d).mkdir(parents=True,exist_ok=True)
for src in (base/'src/task_003_pd1_framework_guided_cdr_design/inputs').glob('*'):
    if src.is_file(): copy_if_missing(src,s3/'inputs'/src.name)
for src in (t3/'evidence/inputs').glob('*'):
    if src.is_file(): copy_if_missing(src,s3/'inputs'/src.name)
for src in (t3/'evidence/reference').glob('*'):
    if src.is_file(): copy_if_missing(src,s3/'inputs'/src.name)
(s3/'configs/workflow_config.yaml').write_text('''task_id: task_003_pd1_framework_guided_cdr_design\nrun_id: 20261110_local_proteinmpnn_boltz2\nmode: historical_local_comparison\ntarget: human_PD1_PDB_4ZQK_chain_B\neditable_region: VH_CDRH3_only\nreference_control: H965\ndesign_tool: ProteinMPNN\nstructure_tool: Boltz2\nrecycling_steps: 3\nselection: retained_existing_top_3\nplatform_submission: not_this_run\n''')
(s3/'logs/README.md').write_text('''# Historical local-run logs\n\nNo separate stdout/stderr log was retained for this earlier local run. The executed commands and stage outcomes are recorded in `execution.md`; raw confidence and structure artifacts are under the matching results run.\n''')
(s3/'execution.md').write_text('''# Execution record — 20261110_local_proteinmpnn_boltz2\n\nTask: `task_003_pd1_framework_guided_cdr_design`\nStatus: `COMPLETED_HISTORICAL_LOCAL_RUN`\n\nThis is the earlier local CDR-H3-only comparison run. ProteinMPNN redesigned the 10-residue H965 CDR-H3 while protecting the framework, light chain and PD-1 target. Twenty designs were generated, 17 were unique by CDR-H3 sequence, and candidates 2, 9 and 11 were structure-predicted with Boltz2. The pending platform run `20261110_pd1_framework_stage0_pending` is separate and produced no candidate-level platform output.\n\nCommands retained by the legacy implementation:\n- `python code/legacy_local_run/prepare_struct.py`\n- `python code/legacy_local_run/design_cdrh3.py`\n- Boltz2 prediction for H965 reference and candidates 2, 9 and 11\n- confidence extraction and candidate comparison\n\nResults: `../../../../../results/task_003_pd1_framework_guided_cdr_design/20261110_local_proteinmpnn_boltz2/`\n''')
prov_hist={
 'task_id':'task_003_pd1_framework_guided_cdr_design',
 'run_id':'20261110_local_proteinmpnn_boltz2',
 'status':'COMPLETED_HISTORICAL_LOCAL_RUN',
 'source_root':'src/task_003_pd1_framework_guided_cdr_design',
 'results_root':'results/task_003_pd1_framework_guided_cdr_design/20261110_local_proteinmpnn_boltz2',
 'workflow_scope':'historical local CDR-H3-only comparison; not the pending six-CDR platform workflow',
 'target':{'name':'human PD-1','pdb':'4ZQK','chain':'B'},
 'reference_control':'H965',
 'design':{'tool':'ProteinMPNN','editable_region':'H965 CDR-H3','generated_count':20,'unique_cdrh3_count':17},
 'structure_prediction':{'tool':'Boltz2','reference_and_candidate_count':4,'new_candidate_ids':['task003_cand11','task003_cand9','task003_cand2']},
 'shortlist':['task003_cand11','task003_cand9','task003_cand2'],
 'platform_run_separation':{'pending_run_id':'20261110_pd1_framework_stage0_pending','submitted':False,'candidate_outputs_claimed':False},
 'inputs':[str(p.relative_to(s3)) for p in s3.joinpath('inputs').glob('*') if p.is_file()],
 'configs':['configs/workflow_config.yaml'],
 'results_link':'results/task_003_pd1_framework_guided_cdr_design/20261110_local_proteinmpnn_boltz2/'
}
json_dump(s3/'provenance.json',prov_hist)

# 3) Task 004 benchmark CSV from retained paper-comparison values.
t4=base/'results/task_004_lcat_reference_fab_cdrh3_reconstruction/20261111_lcat_cdrh3_multworkflow'
bench4=[
 ['AAR','0.4234 ± 0.1334','0.4737','fraction','AbFlow KDD 2026 Table 1 aggregate vs single 5BV7 case','not_directly_comparable','evidence/original_summary.md'],
 ['CAAR','0.2824 ± 0.2037','0.5714','fraction','AbFlow KDD 2026 Table 1 aggregate vs single case','not_directly_comparable','evidence/original_summary.md'],
 ['TM-score','0.9736 ± 0.0090','0.0000','score','AbFlow KDD 2026 Table 1 / CDR-H3 model scope','not_directly_comparable','evidence/original_summary.md'],
 ['lDDT','0.8522 ± 0.0216','98.0–98.9','scale differs: 0–1 vs 0–100','Local lDDT scale differs from published aggregate','not_directly_comparable','evidence/original_summary.md'],
 ['CDR-H3 RMSD','1.83','6.456','Å','AbFlow KDD 2026 Table 2 vs best single-case prediction','not_directly_comparable','evidence/original_summary.md'],
 ['DockQ','0.431','UNAVAILABLE','','No proper ligand-protein DockQ protocol executed','not_executed','evidence/original_summary.md'],
 ['ProteinMPNN generated candidates','20','20','count','Single-case design population','executed','evidence/candidates_all_generated.csv'],
 ['Boltz2 structure-predicted candidates','','3','count','Samples 1, 6 and 9','executed','structures/'],
]
write_csv(t4/'benchmark_comparison.csv',bench4,['metric','published_value','executed_value','unit_or_scale','scope','comparability','source_or_evidence'])
# Replace the uninformative report with retained scientific summary plus canonical links.
orig=(t4/'evidence/original_summary.md').read_text()
report=orig+'\n\n## Canonical package links\n\n- Candidates: `candidates.csv`\n- Shortlist: `shortlist.csv`\n- Generated inventory: `candidates_all_generated.csv`\n- Benchmark table: `benchmark_comparison.csv`\n- Source execution: `../../../src/task_004_lcat_reference_fab_cdrh3_reconstruction/runs/20261111_lcat_cdrh3_multworkflow/execution.md`\n\nPackaging did not rerun design, structure prediction or scoring.\n'
(t4/'report.md').write_text(report)

# 4) Task 005: canonicalize candidate IDs across CSV, FASTA, structures and metrics.
t5=base/'results/task_005_gal3bp_glycan_aware_interface_refinement/20261110_cdrh3_boltz2_glycan_prodigy'
t5c=t5/'candidates.csv'; old5=read_csv(t5c); (t5/'evidence/raw/candidates_evaluated_snapshot.csv').write_text(t5c.read_text())
old5_by={('task005_'+r['candidate_id'] if r['candidate_id'] in {'cand7','cand11','cand17'} else r['candidate_id']):r for r in old5}
raw5=read_csv(t5/'evidence/raw/all_candidates.csv')
base_fields=list(old5[0].keys())
fields=base_fields+[x for x in ['generation_status','cdrh3_sequence','mpnn_score','sample'] if x not in base_fields]
rows=[]
# preserve reference first
if 'ref_bdbv43' in old5_by:
    r={k:'' for k in fields}; r.update(old5_by['ref_bdbv43']); r['generation_status']='reference_control'; rows.append(r)
for x in raw5:
    cid=x['candidate_id'].replace('task005_','')
    canonical='task005_'+cid
    r={k:'' for k in fields}; r.update(old5_by.get(canonical,{})); r['candidate_id']=canonical
    if not r.get('name'): r['name']=canonical
    r['generation_status']='generated_evaluated' if canonical in old5_by else 'generated_not_evaluated'
    r['cdrh3_sequence']=x.get('cdr',''); r['mpnn_score']=x.get('pmnn_score',''); r['sample']=x.get('sample','')
    if not r.get('selection_status'): r['selection_status']='shortlisted' if x.get('shortlisted','').lower()=='true' else 'generated_not_evaluated'
    if not r.get('selection_reason'): r['selection_reason']='Generated by local ProteinMPNN; not structure-predicted in this run.'
    rows.append(r)
write_csv(t5c,rows,fields)
# Update shortlist IDs and metrics IDs.
s5=t5/'shortlist.csv'; sr=read_csv(s5)
for r in sr:
    if r.get('candidate_id','') in {'cand7','cand11','cand17'}: r['candidate_id']='task005_'+r['candidate_id']
write_csv(s5,sr,list(sr[0].keys()))
mt5=t5/'metrics.json'; m5=json.loads(mt5.read_text())
def replace_ids(x):
    if isinstance(x,dict): return {k:replace_ids(v) for k,v in x.items()}
    if isinstance(x,list): return [replace_ids(v) for v in x]
    if isinstance(x,str) and x in {'cand7','cand11','cand17'}: return 'task005_'+x
    return x
json_dump(mt5,replace_ids(m5))

# 5) Update active task-003 report path references; leave legacy evidence text untouched.
r3=t3/'report.md'; txt=r3.read_text()
txt=txt.replace('results/task003_proteinmpnn/seqs/task003_h965_pd1_model_0.fa','results/task_003_pd1_framework_guided_cdr_design/20261110_local_proteinmpnn_boltz2/designed_sequences.fasta')
txt=txt.replace('results/task003_boltz2/ (reference), results/task003_boltz2_cand/ (cand11, cand9, cand2)','results/task_003_pd1_framework_guided_cdr_design/20261110_local_proteinmpnn_boltz2/evidence/reference/ and structures/')
txt=txt.replace('results/task003_boltz2_confidence.json','results/task_003_pd1_framework_guided_cdr_design/20261110_local_proteinmpnn_boltz2/metrics.json')
r3.write_text(txt)
# Update source README to expose both source runs.
src3=base/'src/task_003_pd1_framework_guided_cdr_design/README.md'
s=src3.read_text()
s=s.replace('- `runs/20261110_pd1_framework_stage0_pending/` — machine-readable execution record\n  for the verified stage-0 preparation and pending platform submission.', '- `runs/20261110_pd1_framework_stage0_pending/` — machine-readable execution record\n  for the verified stage-0 preparation and pending platform submission.\n- `runs/20261110_local_proteinmpnn_boltz2/` — matching source record for the historical\n  local ProteinMPNN/Boltz2 comparison result under the same run ID.')
s=s.replace('The current historical local results remain under\n`results/task_003_pd1_framework_guided_cdr_design/` and are not silently relabeled as\nthe pending platform run.', 'The historical local result is paired with\n`results/task_003_pd1_framework_guided_cdr_design/20261110_local_proteinmpnn_boltz2/`.\nIt is not silently relabeled as the pending platform run.')
src3.write_text(s)

# 6) Write path/checksum manifests and fresh validation records.
def fasta_ids(path):
    ids=[]
    if path.exists():
        for line in path.read_text().splitlines():
            if line.startswith('>'): ids.append(line[1:].split()[0].split('|')[0])
    return ids

def validate(task,run,source_run):
    rroot=base/'results'/task/run; sroot=base/'src'/task/'runs'/source_run
    issues=[]; checks={}
    required=['report.md','candidates.csv','shortlist.csv','designed_sequences.fasta','metrics.json','benchmark_comparison.csv','structures','evidence','evidence/validation.json']
    for rel in required:
        checks['exists:'+rel]=(rroot/rel).exists()
        if not checks['exists:'+rel]: issues.append('missing '+rel)
    for rel in ['execution.md','inputs','configs','provenance.json','logs']:
        checks['source_exists:'+rel]=(sroot/rel).exists()
        if not checks['source_exists:'+rel]: issues.append('missing source '+rel)
    # JSON parse all active JSON files in result run.
    json_errors=[]
    for p in rroot.rglob('*.json'):
        if p.name=='validation.json': continue
        try: json.loads(p.read_text())
        except Exception as e: json_errors.append(str(p.relative_to(rroot))+': '+str(e))
    if json_errors: issues.extend('invalid json '+x for x in json_errors)
    # CSV checks.
    csv_checks={}
    candidate_rows=read_csv(rroot/'candidates.csv') if (rroot/'candidates.csv').exists() else []
    shortlist_rows=read_csv(rroot/'shortlist.csv') if (rroot/'shortlist.csv').exists() else []
    bench_rows=read_csv(rroot/'benchmark_comparison.csv') if (rroot/'benchmark_comparison.csv').exists() else []
    for rel,rows in [('candidates.csv',candidate_rows),('shortlist.csv',shortlist_rows),('benchmark_comparison.csv',bench_rows)]:
        p=rroot/rel
        try:
            with p.open(newline='') as f:
                rr=list(csv.reader(f)); hdr=rr[0] if rr else []
                widths=sorted(set(len(x) for x in rr[1:]))
            csv_checks[rel]={'headers':hdr,'row_count':len(rows),'row_widths':widths,'consistent_widths':len(widths)<=1,'unique_headers':len(hdr)==len(set(hdr))}
            if not csv_checks[rel]['consistent_widths'] or not csv_checks[rel]['unique_headers']: issues.append('invalid CSV shape '+rel)
        except Exception as e: issues.append('CSV parse failure '+rel+': '+str(e))
    cand_ids=[r.get('candidate_id','') for r in candidate_rows]
    short_ids=[r.get('candidate_id','') for r in shortlist_rows]
    dup=[x for x in set(cand_ids) if x and cand_ids.count(x)>1]
    missing=[x for x in short_ids if x and x not in set(cand_ids)]
    if dup: issues.append('duplicate candidate IDs: '+','.join(sorted(dup)))
    if missing: issues.append('shortlist IDs absent from candidates: '+','.join(sorted(set(missing))))
    # Structure links.
    structure_links=[]; missing_structures=[]
    for r in candidate_rows:
        sf=(r.get('structure_file') or '').strip()
        if sf:
            structure_links.append({'candidate_id':r.get('candidate_id'),'path':sf,'exists':(rroot/sf).exists()})
            if not (rroot/sf).exists(): missing_structures.append(r.get('candidate_id'))
    if missing_structures: issues.append('missing structure links: '+','.join(missing_structures))
    # FASTA IDs and coverage.
    fids=fasta_ids(rroot/'designed_sequences.fasta') if (rroot/'designed_sequences.fasta').exists() else []
    if len(fids)!=len(set(fids)): issues.append('duplicate FASTA record IDs')
    # Normalize candidate prefix for chain records.
    fasta_candidate_ids=set()
    for fid in fids:
        if fid.startswith('task003_cand'): fasta_candidate_ids.add(fid)
        elif fid.startswith('task005_cand'): fasta_candidate_ids.add(fid)
        elif fid.startswith('rf'): fasta_candidate_ids.add(fid)
        elif fid.startswith('task004_') or fid.startswith('cdr_gen_') or fid.startswith('agcdr_') or fid.startswith('native_'): fasta_candidate_ids.add(fid)
    fasta_missing=sorted(x for x in fasta_candidate_ids if x not in set(cand_ids))
    if fasta_missing: issues.append('FASTA candidate IDs absent from candidates: '+','.join(fasta_missing))
    try: json.loads((rroot/'metrics.json').read_text())
    except Exception as e: issues.append('metrics.json parse failure: '+str(e))
    # Source/result identity.
    try:
        sp=json.loads((sroot/'provenance.json').read_text())
        source_identity=sp.get('run_id')==run and sp.get('task_id',sp.get('task'))==task
        if not source_identity: issues.append('source provenance identity mismatch')
    except Exception as e: source_identity=False; issues.append('source provenance parse failure: '+str(e))
    # Result provenance if present.
    rp=rroot/'evidence/provenance.json'
    result_identity=None
    if rp.exists():
        try:
            x=json.loads(rp.read_text()); result_identity=(x.get('run_id')==run and x.get('task_id',x.get('task'))==task)
            if not result_identity: issues.append('result provenance identity mismatch')
        except Exception as e: issues.append('result provenance parse failure: '+str(e))
    # Mapping manifest with checksums.
    mapping=rroot/'evidence/mappings/path_manifest.json'
    entries=[]
    for rel in ['report.md','candidates.csv','shortlist.csv','designed_sequences.fasta','metrics.json','benchmark_comparison.csv']:
        p=rroot/rel
        if p.exists(): entries.append({'canonical_path':str(p.relative_to(base)),'sha256':sha256(p)})
    manifest={'task_id':task,'run_id':run,'source_run':str(sroot.relative_to(base)),'result_run':str(rroot.relative_to(base)),'legacy_records_preserved':True,'artifacts':entries}
    json_dump(mapping,manifest)
    checksum_ok=all(sha256(base/e['canonical_path'])==e['sha256'] for e in entries)
    if not checksum_ok: issues.append('checksum mismatch in path manifest')
    validation={
      'task_id':task,'run_id':run,'checked_scope':'fresh canonical source/results package validation',
      'validation':{
        'required_paths':checks,
        'source_result_identity':{'source_run_id':source_run,'result_run_id':run,'source_provenance_matches':source_identity,'result_provenance_matches':result_identity},
        'csv':csv_checks,
        'candidate_counts':{'inventory':len(cand_ids),'unique_inventory':len(set(cand_ids)),'shortlist':len(short_ids),'shortlist_unique':len(set(short_ids)),'shortlist_membership_valid':not missing,'duplicate_candidate_ids':dup},
        'fasta':{'records':len(fids),'unique_records':len(set(fids)),'candidate_ids_represented':sorted(fasta_candidate_ids),'coverage_note':'FASTA contains generated/evaluated sequence records only; unmodeled generated candidates remain in candidates.csv/evidence raw inventory.'},
        'structures':{'linked_records':len(structure_links),'missing_links':missing_structures,'links':structure_links},
        'json_parse_errors':json_errors,
        'checksum_manifest':{'path':str(mapping.relative_to(base)),'entries':len(entries),'matches':checksum_ok},
        'issues':issues,
        'validation_status':'passed' if not issues else 'failed',
        'timestamp_utc':datetime.now(timezone.utc).isoformat()
      }
    }
    json_dump(rroot/'evidence/validation.json',validation)
    return validation['validation']

results=[
 ('task_002_pdl1_epitope_targeted_scfv_design','20261110_rf_antibody_boltz2','20261110_rf_antibody_boltz2'),
 ('task_003_pd1_framework_guided_cdr_design','20261110_local_proteinmpnn_boltz2','20261110_local_proteinmpnn_boltz2'),
 ('task_004_lcat_reference_fab_cdrh3_reconstruction','20261111_lcat_cdrh3_multworkflow','20261111_lcat_cdrh3_multworkflow'),
 ('task_005_gal3bp_glycan_aware_interface_refinement','20261110_cdrh3_boltz2_glycan_prodigy','20261110_cdrh3_boltz2_glycan_prodigy'),
]
summary={}
for x in results: summary[x[0]]=validate(*x)
print(json.dumps({k:{'status':v['validation_status'],'issues':v['issues'],'inventory':v['candidate_counts']['inventory'],'shortlist':v['candidate_counts']['shortlist']} for k,v in summary.items()},indent=2))
