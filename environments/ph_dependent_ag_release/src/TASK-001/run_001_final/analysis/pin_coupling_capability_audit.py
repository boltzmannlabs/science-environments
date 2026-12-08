"""Pin candidate source and audit the documented coupling gap, without MD."""
from pathlib import Path
import urllib.request,json,base64,hashlib,datetime
R=Path(__file__).resolve().parents[1];D=R/'tooling/coupled_method_documentation';base='https://api.github.com/repos/math-diff/gromacs-gamd'
def get(url):
 with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'Scientific-implementation-check/1.0'}),timeout=45) as r:return json.load(r)
commit=get(base+'/commits/main');sha=commit['sha'];records=[]
(D/'math_diff_pinned_commit.json').write_text(json.dumps({'commit':sha},indent=2)+'\n')
tree=get(base+'/git/trees/'+sha+'?recursive=1');assert not tree.get('truncated'), 'Resolve truncated tree before source inspection'
source_paths=[entry['path'] for entry in tree['tree'] if entry['path'].endswith('/inputrec.h') or entry['path'].endswith('/gmxpreprocess/readir.cpp')]
assert len(source_paths)==2,source_paths
for path in ['README.md','COPYING',*source_paths]:
 obj=get(base+'/contents/'+path+'?ref='+sha);data=base64.b64decode(obj['content']);local=D/('math_diff_'+path.replace('/','_'));local.write_bytes(data);text=data.decode(errors='replace');records.append({'source_path':path,'local_path':str(local),'sha256':hashlib.sha256(data).hexdigest(),'constant_pH_markers_present':{k:k.lower() in text.lower() for k in ['lambda-dynamics','constant_ph','constantPH','CpHMD']},'GaMD_marker_present':'gamd' in text.lower()})
result={'checked_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'candidate_repository':'https://github.com/math-diff/gromacs-gamd','candidate_commit':sha,'candidate_status':'Unofficial GROMACS-2025.4 GaMD implementation; no documented ready-to-run constant-pH coupling established','existing_CpH_commit':'28807b1162cacd9dc797520bc509d12edca13d1a','existing_CpH_base_version':'2021-beta1-dev-UNCHECKED','source_records':records,'platform_contract':'Inspected MDS_openMM and MDS_Gromacs have no documented CpH/GaMD or reweighting-state configuration','tooluniverse_GaMD_keyword_result':[],'NAMD':'Official 3.0 documentation provides separate GaMD and CpH workflows, including GPU CpH orchestration. Simultaneous coupling and compatible work/acceptance/reweighting were not established; no local namd2/namd3 found on PATH.','no_research_papers_or_expected_outcomes_retrieved':True,'remaining_dependency':'Task stage 7 selects conventional-production representatives from enhanced-sampling basins; it is not an independent arbitrary-start fallback','production_submissions':0,'new_MD_launched':False,'conclusion_scope':'An implementation capability gap in the inspected sources; not a claim that no coupled implementation exists anywhere.'}
(D/'coupling_capability_audit.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
