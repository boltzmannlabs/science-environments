from pathlib import Path
import json,csv,hashlib,math,zipfile,compileall,re
from Bio.PDB import PDBParser
from Bio.SeqUtils import seq1
from rdkit import Chem
ROOT=Path(__file__).resolve().parents[1]
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
read=lambda p:json.loads((ROOT/p).read_text())
required=['parent_inputs.json','designed_sequences.fasta','variant_manifest.csv','metrics.json','shortlist.csv','benchmark_comparison.csv','report.md','task.md','config.yaml','reaction.json','structure_manifest.json','run.json','result.json','REPORT.md','models_used.json','requirements.lock.txt','software_provenance.json','eligible_shortlist.csv']
assert all((ROOT/p).is_file() for p in required)
inputs=read('parent_inputs.json');seq=inputs['sequence'];expected='a527d8dc53cb2ca85beb237368432168d2ead78e825e076b5005a89f0843f9ba';assert len(seq)==498 and hashlib.sha256(seq.encode()).hexdigest()==expected
lib=read('source_inputs/library.json');assert len(lib)==5 and len({x['seq_id'] for x in lib})==5 and len({x['sequence'] for x in lib})==5
protected=read('source_inputs/mutation_policy.json')['protected_positions']
for x in lib[1:]:
    dif=[i+1 for i,(a,b) in enumerate(zip(seq,x['sequence'])) if a!=b];assert dif==[x['position']] and x['position'] not in protected
metrics=read('metrics.json');assert len(metrics['candidates_and_parent'])==5 and metrics['candidate_count']==4 and metrics['eligible_shortlist_count']==0
config_hash=sha(ROOT/'config.yaml');assert metrics['config_sha256']==config_hash==read('run.json')['config_sha256']
assert sum(1 for row in csv.DictReader((ROOT/'shortlist.csv').open()))==4
assert len(list(csv.DictReader((ROOT/'eligible_shortlist.csv').open())))==0
assert len(list(csv.DictReader((ROOT/'variant_manifest.csv').open())))==5
parser=PDBParser(QUIET=True);structures=list((ROOT/'structures').glob('*_holo_geometric.pdb'));assert len(structures)==7
for p in structures:
    st=parser.get_structure('check',p);r=[x for x in st.get_residues() if x.id[0]==' '];assert [x.id[1] for x in r]==list(range(1,499));s=''.join(seq1(x.resname) for x in r);assert s in {x['sequence'] for x in lib}
    cu=[x for x in st.get_atoms() if x.element=='CU'];assert len(cu)==4 and len({x.parent.id[1] for x in cu})==4
    assert not any(x.element in ['H','D'] for x in st.get_atoms())
    for pos in [102,104,150,152,411,414,416,470,472,476]:assert seq1(r[pos-1].resname)=='H'
    assert seq1(r[470].resname)=='C' and seq1(r[480].resname)=='M'
ledger=read('raw_outputs/job_ledger.json');assert len(ledger)==10 and len({x['doc_id'] for x in ledger})==10
for job in ledger:
    assert job['platform_status']=='Success'
    for a in job['downloaded_artifacts']:assert sha(ROOT/a['path'])==a['sha256']
thermo=list((ROOT/'raw_outputs/thermompnn/extracted').glob('*.csv'));assert len(thermo)==2
for p in thermo:assert len(list(csv.DictReader(p.open())))==9960
q=list(csv.DictReader((ROOT/'raw_outputs/molprobity_normalized/extracted/candidate_summary.csv').open()));assert len(q)==7 and all(x['status']=='measured' for x in q)
audit=read('raw_outputs/preparation_audit.json');assert len(audit['records'])==7
for row in audit['records']:assert row['raw_bond_outliers_with_H_D']+row['raw_bond_outliers_heavy_only']==row['raw_bond_outlier_count']
for model in ['baLAC_TCCC11368_WT_rep2','baLAC_TCCC11368_WT_rep3','baLAC_T257S']:
    row=next(x for x in q if x['candidate_id']==model);assert int(row['bond_outliers'])==0
m=Chem.MolFromSmiles(read('reaction.json')['substrate_smiles']);assert m and Chem.GetFormalCharge(m)==-2
assert not any('ARTICLE-' in str(p) for p in (ROOT/'source_inputs').rglob('*'))
assert compileall.compile_dir(ROOT/'scripts',quiet=1)
# Record only task deliverables, not the isolated environment or bytecode.
files=sorted(p for p in ROOT.rglob('*') if p.is_file() and '.venv' not in p.parts and '__pycache__' not in p.parts and p.name not in ['artifact_manifest.json','verification.json','task_001_results.zip'])
for p in files:
    if p.suffix in ['.json','.yaml','.md','.csv','.txt','.py']:
        text=p.read_text(errors='replace');assert not re.search(r'X-Goog-Signature=[0-9a-fA-F]{30,}',text) and not re.search(r'\bsk-[A-Za-z0-9]{30,}',text),str(p)
manifest=[{'path':str(p.relative_to(ROOT)),'bytes':p.stat().st_size,'sha256':sha(p)} for p in files]
(ROOT/'artifact_manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
checks={'canonical_parent_identity':'verified','single_mutation_constraint':'4/4 verified','protected_ligands':'retained in all 7 geometric models','holo_structure_count':len(structures),'copper_atoms_per_model':4,'reported_prediction_record_coverage':'WT + four variants for all sequence predictors','parent_structure_records':3,'ThermoMPNN_parent_coverage':'2/3 returned; no top-up','MolProbity_normalized_coverage':7,'original_download_job_count':len(ledger),'job_output_hashes':'verified','eligible_shortlist_count':0,'all_expected_filenames':'present','scientific_completion':'Full environment mechanics not executed: see raw_outputs/stage_execution.json','full_mechanistic_success':False,'artifact_file_count_excluding_environment':len(manifest),'artifact_bytes_excluding_environment':sum(x['bytes'] for x in manifest)}
(ROOT/'verification.json').write_text(json.dumps(checks,indent=2)+'\n')
archive=ROOT/'task_001_results.zip'
with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED) as z:
    for item in manifest:z.write(ROOT/item['path'],item['path'])
    for f in ['artifact_manifest.json','verification.json']:z.write(ROOT/f,f)
with zipfile.ZipFile(archive) as z:
    assert z.testzip() is None and len(z.namelist())==len(manifest)+2
checks['bundle_archive']=str(archive);checks['archive_sha256']=sha(archive);checks['archive_bytes']=archive.stat().st_size
# Archive metadata stays external so the archive does not recursively contain its own hash.
(ROOT/'archive_integrity.json').write_text(json.dumps({k:checks[k] for k in ['bundle_archive','archive_sha256','archive_bytes']},indent=2)+'\n')
print(json.dumps(checks,indent=2))
