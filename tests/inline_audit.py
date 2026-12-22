"""Audit 49 rendered lessons. TARAZ_SCAN_OUT exports metrics. TARAZ_SCAN_ROOT collects comparison metrics for an older release."""
import json,os,shutil,threading
from pathlib import Path
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from playwright.sync_api import sync_playwright
root=Path(os.getenv('TARAZ_SCAN_ROOT',Path(__file__).resolve().parents[1]))
baseline=bool(os.getenv('TARAZ_SCAN_ROOT'))
class Local(SimpleHTTPRequestHandler):
 def __init__(self,*a,**kw):super().__init__(*a,directory=str(root),**kw)
 def log_message(self,*args):pass
server=ThreadingHTTPServer(('127.0.0.1',0),Local)
threading.Thread(target=server.serve_forever,daemon=True).start()
errors=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=shutil.which('chromium'),args=['--no-sandbox'])
 p=b.new_page(viewport={'width':340,'height':850},service_workers='block',reduced_motion='reduce')
 p.on('pageerror',lambda e:errors.append(str(e)))
 p.goto(f'http://127.0.0.1:{server.server_port}/#book')
 r=p.evaluate
 import hashlib
 results=[]
 for i in range(49):
  r("i=>{history.replaceState(null,'','#unit/'+i);render();for(let d of document.querySelectorAll('.unitBody details'))d.open=true}",i)
  r('document.fonts.ready')
  r("()=>new Promise(ok=>requestAnimationFrame(()=>requestAnimationFrame(()=>ok(true))))")
  results.append(r(r"""i=>{
   let a=document.querySelector('.unitBody'),all=s=>Array.from(a.querySelectorAll(s)).filter(e=>!e.closest('.stepList,.mobileLabel')),w=document.createTreeWalker(a,4),bad=[],glue=[],over=[];
   while(w.nextNode()){
    let n=w.currentNode,s=n.data;
    if(n.parentElement.closest('svg'))continue;
    if(/[`*'\u0900-\u097fˣʸʰʳᵀᵃᵇᵉᵏᵐᵖᵗᵘᶜ⁰¹²³⁴⁵⁶⁷⁸⁹ⁿ⁻₀-₉]|\b(?:HG|Bin|Mult|Pois|Geo|rank|adj|det)\(|p\s*[-−]\s*value/i.test(s))bad.push(s.slice(0,120));
    if(/[ء-غف-يپچژگکۀی][A-Za-z0-9۰-۹]|[A-Za-z0-9۰-۹][ء-غف-يپچژگکۀی]/.test(s))glue.push(s.slice(0,90))
   }
   for(let e of all('summary,td,th,p,.tm,h3,h4,figcaption'))if(e.clientWidth&&e.scrollWidth>e.clientWidth+3&&!e.closest('thead'))over.push([e.tagName,e.textContent.slice(0,38),e.clientWidth,e.scrollWidth])
   let m=all('.tm'),inline=m.filter(e=>!e.closest('.relation>div[dir=ltr],.figureMath'))
   for(const e of m)if(e.getClientRects().length&&!e.closest('thead')&&
     (e.clientWidth<2||Array.from(e.children).some(v=>Number(v.style.zoom||1)<.78)||
      [...e.querySelectorAll('.mathPan')].some(x=>x.scrollWidth>x.clientWidth+1)||
      [...e.querySelectorAll('math')].some(m=>[m,...m.querySelectorAll('*')].some(x=>parseFloat(getComputedStyle(x).fontSize)*Number(m.style.zoom||1)<12))))over.push(['shrunken',e.dataset.expr]);
   const blocks=all('h3,h4,p,li,td,th,summary,figcaption,.studyTable>.row>strong,.relation>div[dir=ltr],.figureMath>div').map(e=>{
     let copy=e.cloneNode(true);copy.querySelectorAll('button,.mobileLabel').forEach(v=>v.remove());
     return [e.tagName,copy.innerHTML.replace(/ style="zoom: [^"]*"/g,'').replace(/ fitted/g,''),...Array.from(e.querySelectorAll('.tm'),v=>getComputedStyle(v).display)]
   });
   let trial=all('.tryIt summary .tm').filter(e=>getComputedStyle(e).display!=='inline-flex').length;
   const stat=['msup','msub','msubsup','mfrac','munder','munderover','mo[form=prefix]','.statLabel','.examRef'].map(s=>[s,all(s).length]);
   return {i,trial,blocks,stat:Object.fromEntries(stat),subject:S[Q.find(q=>q.lessonId===i).s],count:m.length,inline:inline.length,bad,glue,over,ex:all('.tryIt').length,width:document.documentElement.scrollWidth}
  }""",i))
  x=results[-1]
  x['blocks']=[hashlib.sha256(json.dumps(b).encode()).hexdigest()[:24] for b in x['blocks']]
 assert len(results)==49 and len(set(x['subject'] for x in results))==8
 assert sum(x['ex'] for x in results)==332
 if os.getenv('TARAZ_SCAN_OUT'):Path(os.environ['TARAZ_SCAN_OUT']).write_text(json.dumps(results,ensure_ascii=False))
 assert not errors,errors
 if not baseline:
  for x in results:
   assert not (x['bad'] or x['glue'] or x['over'] or x['trial'] or x['width']>340),{k:v for k,v in x.items() if k!='blocks'}
  print('PASS 49 units, eight subjects, 332 exercises at 340px, no flagged markup, collisions or overflow')
 else:print('Baseline scanned',len(results))
 b.close()
server.shutdown()
