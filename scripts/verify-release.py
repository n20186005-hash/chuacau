"""Verify the built and served multilingual release. No private analytics data."""
import concurrent.futures, hashlib, json, re, sys, urllib.request, urllib.error
from pathlib import Path
from html.parser import HTMLParser
import xml.etree.ElementTree as ET
from urllib.parse import urlparse, urljoin
base = sys.argv[1] if len(sys.argv)>1 else 'http://127.0.0.1:8787'
class Page(HTMLParser):
 def __init__(self): super().__init__(); self.links=[]; self.h1=0; self.lang=''; self.faq=0; self.canonical=[]; self.alternates={}; self.noindex=False; self.images=[]
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if tag=='html': self.lang=a.get('lang','')
  if tag=='h1': self.h1+=1
  if tag=='details': self.faq+=1
  if tag=='img': self.images.append(a.get('src',''))
  if tag=='a': self.links.append(a.get('href',''))
  if tag=='meta' and a.get('name')=='robots' and 'noindex' in a.get('content',''): self.noindex=True
  if tag=='link' and a.get('rel')=='canonical': self.canonical.append(a.get('href'))
  if tag=='link' and a.get('rel')=='alternate': self.alternates[a.get('hreflang')]=a.get('href')
def get(path):
 try:
  with urllib.request.urlopen(base.rstrip('/')+path,timeout=30) as r: return r.status,r.read().decode('utf8'),dict(r.headers)
 except urllib.error.HTTPError as e: return e.code,e.read().decode('utf8'),dict(e.headers)
ns={'s':'http://www.sitemaps.org/schemas/sitemap/0.9'}
status,index,_=get('/sitemap-index.xml'); assert status==200
sm=ET.fromstring(index); urls=[]
for loc in sm.findall('.//s:loc',ns):
 code,body,_=get(urlparse(loc.text).path); assert code==200
 urls += [x.text for x in ET.fromstring(body).findall('./s:url/s:loc',ns)]
assert len(urls)==60, f'expected 60 indexed URLs, got {len(urls)}'
paths=[urlparse(u).path for u in urls]; errors=[]; observations=[]
def check(path):
 code,body,headers=get(path); p=Page(); p.feed(body); issues=[]
 if code!=200: issues.append(f'HTTP {code}')
 if p.h1!=1: issues.append(f'H1 count {p.h1}')
 if p.canonical!=['https://chuacau.org'+path]: issues.append(f'canonical {p.canonical}')
 if p.noindex: issues.append('unexpected noindex')
 expected='zh-Hant' if path.startswith('/zh/') else 'en' if path.startswith('/en/') else 'vi'
 if p.lang!=expected: issues.append(f'language {p.lang}')
 if set(p.alternates)!= {'vi','en','zh-Hant','x-default'}: issues.append('incomplete hreflang')
 if any(urlparse(u).path not in paths for u in p.alternates.values()): issues.append('hreflang points outside indexed set')
 is_topic = path.strip('/').split('/')[-1] not in ['en','zh','guide','cam-nang-chua-cau','privacy','terms','cookie-settings','chinh-sach-quyen-rieng','dieu-khoan-dich-vu','cai-dat-cookie','']
 if is_topic:
  if p.faq!=3: issues.append(f'FAQ count {p.faq}')
  scripts=re.findall(r'<script type="application/ld\+json">(.*?)</script>',body)
  graphs=[json.loads(x) for x in scripts]
  faq=[n for g in graphs for n in g.get('@graph',[]) if n.get('@type')=='FAQPage']
  if len(faq)!=1 or len(faq[0]['mainEntity'])!=3: issues.append('FAQ schema mismatch')
 if '/Users/' in body or '<!--' in body: issues.append('private path or HTML comment exposed')
 if not re.search(r'<meta name="description" content="[^"]+"',body): issues.append('missing description')
 return {'path':path,'http':code,'h1':p.h1,'faq':p.faq,'issues':issues,'hash':hashlib.sha256(body.encode()).hexdigest()}
with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool: observations=list(pool.map(check,paths))
for r in observations:
 if r['issues']: errors.append(r)
for path in ['/does-not-exist-481/','/404/','/404','/404.html']:
 code,body,h=get(path)
 if code!=404 or 'noindex' not in (h.get('X-Robots-Tag','')+body): errors.append({'path':path,'http':code,'issue':'404/noindex'})
for p in Path('dist/client').glob('*/index.html'):
 path='/'+p.parent.name+'/'
 if path in paths: continue
 code,body,_=get(path)
 if code!=200 or '<meta name="robots" content="noindex, follow"' not in body: errors.append({'path':path,'issue':'legacy must remain accessible/noindex'})
report={'base':base,'indexed_urls':len(paths),'observations':observations,'errors':errors}
print(json.dumps(report,ensure_ascii=False,indent=2)); sys.exit(bool(errors))
