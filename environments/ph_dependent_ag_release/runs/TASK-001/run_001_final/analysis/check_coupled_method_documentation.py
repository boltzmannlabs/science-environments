"""Retrieve implementation documentation only; no research/outcome literature."""
from pathlib import Path
import urllib.request,json,re
from html.parser import HTMLParser
from urllib.parse import urljoin
R=Path(__file__).resolve().parents[1];D=R/'tooling/coupled_method_documentation';D.mkdir(exist_ok=True)
class Links(HTMLParser):
 def __init__(self):super().__init__();self.links=[];self.link=None;self.text=''
 def handle_starttag(self,tag,attrs):
  if tag=='a':self.link=dict(attrs).get('href');self.text=''
 def handle_data(self,data):
  if self.link:self.text+=data
 def handle_endtag(self,tag):
  if tag=='a' and self.link:self.links.append((self.link,self.text.strip()));self.link=None
urls=['https://www.ks.uiuc.edu/Research/namd/3.0/ug/','https://www.ks.uiuc.edu/Research/namd/3.0.2/ug/']
records=[]
for i,url in enumerate(urls):
 try:
  req=urllib.request.Request(url,headers={'User-Agent':'Scientific-method-capability-check/1.0'})
  with urllib.request.urlopen(req,timeout=40) as response:data=response.read().decode('utf-8',errors='replace');status=response.status
  (D/('namd_index_'+str(i)+'.html')).write_text(data);parser=Links();parser.feed(data)
  found=[{'url':urljoin(url,href),'title':title} for href,title in parser.links if re.search('Gaussian|constant.?pH|accelerated|pH simulation',title,re.I)]
  records.append({'url':url,'HTTP_status':status,'method_documentation_links':found});print(json.dumps(records[-1],indent=2))
  if found:
   for j,entry in enumerate(found):
    try:
     with urllib.request.urlopen(entry['url'],timeout=40) as response:html=response.read().decode('utf-8',errors='replace')
     (D/('namd_method_'+str(i)+'_'+str(j)+'.html')).write_text(html)
     text=re.sub('<[^>]+>',' ',html);text=re.sub(r'\s+',' ',text)
     snippets=[text[max(0,m.start()-350):m.end()+650] for m in re.finditer('incompatib|constant.?pH|GaMD|Gaussian|not supported|not available',text,re.I)]
     print(json.dumps({'url':entry['url'],'snippets':snippets[:25]},indent=2))
    except Exception as e:print(json.dumps({'url':entry['url'],'error':str(e)}))
   break
 except Exception as e:records.append({'url':url,'error':str(e)});print(json.dumps(records[-1]))
(D/'discovery.json').write_text(json.dumps(records,indent=2)+'\n')
