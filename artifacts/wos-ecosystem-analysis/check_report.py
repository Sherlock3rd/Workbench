from pathlib import Path
from html.parser import HTMLParser
from concurrent.futures import ThreadPoolExecutor
import json,urllib.request,hashlib,re,sys
ROOT=Path(__file__).parent
class Check(HTMLParser):
 def __init__(self):
  super().__init__();self.ids=[];self.hrefs=[];self.imgs=[];self.sections=0;self.text=[]
 def handle_starttag(self,tag,attrs):
  d=dict(attrs)
  if 'id' in d:self.ids.append(d['id'])
  if tag=='a':self.hrefs.append(d.get('href',''))
  if tag=='img':self.imgs.append(d)
  if tag=='section':self.sections+=1
 def handle_data(self,s):self.text.append(s)
p=Check();html=(ROOT/'index.html').read_text(encoding='utf-8');p.feed(html)
broken=[h for h in p.hrefs if h.startswith('#') and h[1:] not in p.ids]
assert not broken,broken
assert len(p.ids)==len(set(p.ids)),'duplicate ids'
assert all(i.get('alt') and i.get('src','').startswith('data:image/') for i in p.imgs)
assert '\ufffd' not in html
assert 'core-design-thinking-spec.md' in html
sources=json.loads((ROOT/'sources.json').read_text(encoding='utf-8'))
def probe(s):
 try:
  req=urllib.request.Request(s['url'],headers={'User-Agent':'Mozilla/5.0'})
  with urllib.request.urlopen(req,timeout=18) as r:
   body=r.read();code=r.status
   (ROOT/'evidence').mkdir(exist_ok=True)
   (ROOT/'evidence'/f"{s['id']}.html").write_bytes(body)
   return {'id':s['id'],'http_status':code,'bytes':len(body),'final_url':r.url}
 except Exception as e:return {'id':s['id'],'result':str(e)}
if '--static-only' in sys.argv:
 results=json.loads((ROOT/'validation.json').read_text(encoding='utf-8'))['sources']
else:
 with ThreadPoolExecutor(max_workers=8) as pool:results=list(pool.map(probe,sources))
report={'date':'2026-10-15','chapters':p.sections,'inline_images':len(p.imgs),'internal_links':len([h for h in p.hrefs if h.startswith('#')]),'broken_internal_links':broken,'han_characters':len(re.findall('[\u4e00-\u9fff]',html)),'sources':results,'html_sha256':hashlib.sha256(html.encode()).hexdigest(),'framework_sha256':hashlib.sha256(Path('D:/charlie/Dobe/spec/core-design-thinking-spec.md').read_bytes()).hexdigest(),'note':'HTTP reachability is separate from browser/web-tool content verification. Some sites may restrict automated clients; no failed check is claimed as a verified live link.'}
(ROOT/'validation.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({k:v for k,v in report.items() if k!='sources'},ensure_ascii=False))
print(json.dumps(results,ensure_ascii=False))
