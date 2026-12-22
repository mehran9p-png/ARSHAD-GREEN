"""Audit rendered pages and every answer. Set TARAZ_COVERAGE to export the evidence."""
import json,os,shutil,threading
from pathlib import Path
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]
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
 r("""()=>{
 window.survey=(area,tag,layout)=>{
 const all=[...area.querySelectorAll('.tm')].filter(x=>!x.closest('.mobileLabel,.stepList')),raw=[],width=[],small=[],extra=[];
 const walk=document.createTreeWalker(area,NodeFilter.SHOW_TEXT);
 while(walk.nextNode()){
  const el=walk.currentNode,txt=el.data.replace(/_{2,}/g,'');
  if(el.parentElement.closest('.dispute,button,svg'))continue;
  if(/[_^]|sqrt\\(/.test(txt))raw.push(txt.slice(0,150));
  if(!el.parentElement.closest('.tm')&&/[∑Σ√∫]|[a-zA-Z0-9]\\s*\\/\\s*[a-zA-Z0-9]|[α-ω][₀-₉]/.test(txt))extra.push(txt.slice(0,125))
 }
 for(const x of all){
  if(!x.querySelector('math')||x.querySelector('merror'))raw.push(x.dataset.expr);
  if(!layout||!x.clientWidth||x.closest('.multi thead'))continue;
  const rect=x.getBoundingClientRect();
  if(rect.left< -1||rect.right>341||x.scrollWidth>x.clientWidth+2)width.push([x.dataset.expr,rect.left,rect.right,x.clientWidth,x.scrollWidth]);
  if([...x.querySelectorAll('math')].some(m=>{
    const z=Number(m.style.zoom||1);
    return z<.78||[m,...m.querySelectorAll('*')].some(e=>parseFloat(getComputedStyle(e).fontSize)*z<12);
  }))small.push(x.dataset.expr)
 }
 const counts=Object.fromEntries(['mfrac','msqrt','mroot','mtable','munder','munderover','msub','msup','msubsup'].map(n=>[n,area.querySelectorAll(n).length]));
 return {tag,count:all.length,raw,width,small,extra,counts,exercises:area.querySelectorAll('.tryIt').length,exerciseMath:area.querySelectorAll('.tryIt .tm').length,expressions:all.map(e=>e.dataset.expr)}
 };
 }""")
 rows=[]
 for i in range(49):
  r("""i=>{history.replaceState(null,'','#unit/'+i);render();for(const d of document.querySelectorAll('.unitBody details'))d.open=true}""",i)
  r('document.fonts.ready');r('()=>new Promise(ok=>requestAnimationFrame(()=>requestAnimationFrame(()=>ok(true))))')
  x=r("""i=>{const area=document.querySelector('.unitBody');return {...survey(area,'unit/'+i,true),subject:Q.find(q=>q.lessonId===i).s,title:lessonNames[i],pageWidth:document.documentElement.scrollWidth}}""",i)
  rows.append(x)
  if x['raw'] or x['width'] or x['pageWidth']>341:print(i,x['raw'][:2],x['width'][:2],x['pageWidth'])
  if i==25:
   assert r("""()=>{const f=s=>[...document.querySelectorAll('.relation .tm')].find(e=>e.dataset.expr.startsWith(s));
   return f('NPV_CE =').querySelectorAll('msub').length>=4&&f('NPV_CE =').querySelector('mfrac')!==null&&
   f('MIRR =').querySelector('msup mfrac')!==null&&f('MIRR =').querySelectorAll('msub').length===2&&
   f('ΔOCF =').textContent==='ΔOCF=(ΔRev−ΔCost)(1−T)+ΔDep×T'}""")
  if i==9:assert r("""[...document.querySelectorAll('mtable')].some(m=>m.querySelectorAll('mtr').length===3&&m.querySelectorAll('mtd').length===9)""")
  if i==8:assert r("""!!document.querySelector('munder')&&!!document.querySelector('msqrt')&&[...document.querySelectorAll('msubsup')].some(e=>e.textContent==='∫ab')""")
 # Exercise the entire reference library, not just the first 12 cards.
 for width in (340,390,1366):
  p.set_viewport_size(dict(width=width,height=850))
  metrics=[r((root/'tests/measure.js').read_text(encoding='utf8'),i) for i in range(-1,49)]
  assert len(metrics)==50 and metrics[0]['boxes']>=800 and sum(m['boxes'] for m in metrics[1:])>10000
  assert all(not (m['internal'] or m['small'] or m['children'] or m['page']) for m in metrics),[m for m in metrics if m['internal'] or m['small'] or m['children'] or m['page']][:3]
  print('PASS',width,'minimum',min(m['min'] for m in metrics),'internal overflow 0')
 p.set_viewport_size(dict(width=340,height=850))
 # Measure solutions using the real solution component, at a conservative mobile card width.
 r("root.innerHTML='<article id=probe style=\"width:245px;max-width:100%\"></article>'")
 for n in range(0,1720,80):
  r("n=>{$('#probe').innerHTML=Q.slice(n,n+80).map(q=>'<section data-id=\"'+q.id+'\">'+solutionText(q)+'</section>').join('')}",n)
  r('()=>new Promise(ok=>requestAnimationFrame(()=>requestAnimationFrame(()=>ok(true))))')
  rows+=r("""()=>Array.from(document.querySelectorAll('#probe>section'),el=>({...survey(el.querySelector('.reading'),el.dataset.id,true),subject:byId[el.dataset.id].s}))""")
 rows+=r("""()=>L.flatMap((chapters,s)=>chapters.map((c,i)=>{const el=document.createElement('div');el.innerHTML=c.slice(1).map(t=>TarazMath.inline(t)).join('<br>');return {...survey(el,'lesson/'+s+'/'+i,false),subject:s}}))""")
 assert len(rows)>=1769 and sum(x['exercises'] for x in rows)==332
 if os.getenv('TARAZ_COVERAGE'):Path(os.environ['TARAZ_COVERAGE']).write_text(json.dumps(rows,ensure_ascii=False,indent=1))
 print('Counts', {key:sum(len(x[key]) if isinstance(x[key],list) else x[key] for x in rows) for key in ['count','raw','width','extra','small','exerciseMath']})
 assert not errors,errors
 assert not any(x['raw'] or x['width'] or x['small'] or x.get('pageWidth',0)>341 for x in rows)
 print('PASS all 49 units, 332 exercises, 1720 solutions, summaries, mobile geometry, required MathML structures')
 b.close()
server.shutdown()
