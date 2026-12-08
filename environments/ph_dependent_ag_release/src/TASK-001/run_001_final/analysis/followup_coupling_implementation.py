"""Inspect software implementation docs and repository metadata, not study outcomes."""
from pathlib import Path
from html.parser import HTMLParser
import urllib.request,urllib.parse,re,json,concurrent.futures,subprocess
R=Path(__file__).resolve().parents[1];D=R/'tooling/coupled_method_documentation'
class Links(HTMLParser):
 def __init__(self):super().__init__();self.links=[];self.a=None;self.text=''
 def handle_starttag(self,tag,attrs):
  if tag=='a':self.a=dict(attrs).get('href');self.text=''
 def handle_data(self,data):
  if self.a:self.text+=data
 def handle_endtag(self,tag):
  if tag=='a' and self.a:self.links.append((self.a,self.text.strip()));self.a=None
p=Links();p.feed((D/'namd_method_0_3.html').read_text());urls=[urllib.parse.urljoin('https://www.ks.uiuc.edu/Research/namd/3.0/ug/node72.html',h) for h,t in p.links if re.search('Overview|Implementation|Commands|Required|Analysis',t,re.I) and 'node' in h]
queries=['GaMD GROMACS in:name,description','constant-pH GaMD in:name,description','constantph gamd in:readme']
urls+=['https://api.github.com/search/repositories?q='+urllib.parse.quote(q)+'&per_page=10' for q in queries]
def get(url):
 try:
  with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'Scientific-implementation-check/1.0','Accept':'application/json' if 'api.github.com' in url else 'text/html'}),timeout=40) as response:data=response.read().decode()
  name='software_'+str(urls.index(url))+('.json' if 'api.github.com' in url else '.html');(D/name).write_text(data)
  if 'api.github.com' in url:
   x=json.loads(data);return {'url':url,'total_count':x['total_count'],'repositories':[{'name':i['full_name'],'url':i['html_url'],'description':i['description'],'license':i.get('license')} for i in x['items']]}
  text=re.sub(r'\s+',' ',re.sub('<[^>]+>',' ',data));matches=list(re.finditer('incompatib|GaMD|accelMD|alchBond|supported|GPU|constraint|dihedral|boost',text,re.I));return {'url':url,'matches':[text[max(0,m.start()-180):m.end()+400] for m in matches[:18]]}
 except Exception as e:return {'url':url,'error':str(e)}
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:records=list(pool.map(get,urls))
(D/'followup_discovery.json').write_text(json.dumps(records,indent=2)+'\n');print(json.dumps(records,indent=2))
p=subprocess.run(['bash','-lc','command -v namd3 namd2 vmd; apt-cache policy namd'],capture_output=True,text=True,timeout=30);(D/'namd_local_discovery.log').write_text(p.stdout+p.stderr);print('Local engine discovery:',p.stdout,p.stderr)
