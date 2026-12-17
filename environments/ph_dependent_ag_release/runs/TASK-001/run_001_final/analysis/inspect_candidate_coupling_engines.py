"""Read candidate engine implementation metadata/docs without executing code."""
from pathlib import Path
import urllib.request,json,base64,concurrent.futures,subprocess
R=Path(__file__).resolve().parents[1];D=R/'tooling/coupled_method_documentation'
repos=['math-diff/gromacs-gamd','emptyewer/gromacs-gamd','openmm/openmm-cph']
def inspect(repo):
 results={'repository':repo}
 for endpoint in ['', '/readme']:
  url='https://api.github.com/repos/'+repo+endpoint
  try:
   with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'Scientific-implementation-check/1.0'}),timeout=40) as response:obj=json.load(response)
   if endpoint:
    data=base64.b64decode(obj['content']).decode();(D/(repo.replace('/','_')+'_README.md')).write_text(data);results['README']=data[:22000]
   else:results['metadata']={k:obj.get(k) for k in ['html_url','default_branch','pushed_at','archived','license','description']}
  except Exception as e:results[endpoint or 'metadata']={'error':str(e)}
 return results
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:records=list(pool.map(inspect,repos))
(D/'candidate_engine_documentation.json').write_text(json.dumps(records,indent=2)+'\n');print(json.dumps(records,indent=2))
p=subprocess.run(['git','ls-remote','--heads','https://gitlab.com/gromacs-constantph/constantph.git'],capture_output=True,text=True,timeout=60);(D/'constantph_remote_branches.log').write_text(p.stdout+p.stderr);print('CpH source branches:',p.stdout,p.stderr)
