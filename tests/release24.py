"""Release acceptance. Run with Chromium on PATH or CHROMIUM set to its executable."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import os,json,hashlib,shutil,re
root=Path(__file__).resolve().parents[1]
from acceptance import scenarios,assert_flows,assert_semantic,check_numbers
report={}
def check(n,value,details):
 assert value,(n,details)
 report[str(n)]=details
 print("PASS",n,str(details)[:120],flush=True)
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROMIUM') or shutil.which('chromium'))
 p=b.new_page(viewport=dict(width=340,height=850),reduced_motion='reduce',offline=True)
 errors=[]
 p.on('pageerror',lambda e:errors.append(str(e)))
 p.add_init_script("localStorage.setItem('taraz-intro-v1','1')")
 p.goto((root/'index.html').as_uri()+'#book')
 r=p.evaluate
 def go(s):
  r("s=>{history.replaceState(null,'','#'+s);render();scrollTo(0,0)}",s)
  assert 'این صفحه در دسترس نیست' not in p.inner_text('main')
 result=r(r"""()=>{
 const list=[];
 for(let i=0;i<49;i++){
  history.replaceState(null,'','#unit/'+i);render();
  const el=document.querySelector('.unitBody'),all=x=>Array.from(el.querySelectorAll(x)),one=x=>el.querySelector(x);
  const lines=(StudyGuides[i]||FinanceGuides[lessonNames[i]]||RiskGuides[lessonNames[i]])[5];
  let expr=all('.tm').map(x=>x.dataset.expr);
  const bad=expr.filter(e=>e.split('(').length!==e.split(')').length||/^[=×]|[=+]$/.test(e));
  const wc=x=>x?x.textContent.trim().split(/\s+/).length:0;
  const ab=codes(lines.join(' ')),math=codes(expr.join(' '));
  let raw=[];
  let walker=document.createTreeWalker(el,NodeFilter.SHOW_TEXT);
  while(walker.nextNode()){
   let n=walker.currentNode;
   if(!n.parentElement.closest('.tm')&&/[⁰¹²³⁴⁵⁶⁷⁸⁹₀-₉]|[*]{2}/.test(n.data))raw.push(n.data.slice(0,50));
  }
  list.push({i,bad,raw,bar:all('h3,h4').filter(x=>x.textContent.includes('|')).length,
  broken:all('h3,h4').filter(x=>x.querySelector('br')||x.textContent.includes('•')).length,
  missing:ab.filter(x=>!meaning(i,x)),mathMissing:math.filter(x=>!meaning(i,x)),terms:ab.length,math:math.length,
  opening:!!one('#guide0 .orientation ol'),closing:all('.takeaways li').length,
  ex:all('.tryIt').length,right:all('#guide6 .tryIt').length,passages:all('#guide6 .passage').length,
  deep:wc(one('.extended')),words:wc(el),star:all('img').some(x=>x.alt.includes('*')),
  bold:lines.filter(s=>(cleanText(s).match(/\*\*/g)||[]).length%2).length,
  firstMissing:ab.filter(t=>!all('.firstWords .wordDef bdi:first-child').some(el=>el.textContent===t)),
  glossary:ab.filter(t=>!all('.unitWords .wordDef bdi:first-child').some(el=>el.textContent===t))});
 }
 return list;
 }""")
 print("METRICS",json.dumps(result,ensure_ascii=False),flush=True)
 sem=r((root/'tests/semantic.js').read_text(encoding='utf8'))
 print('SEMANTIC',json.dumps(sem,ensure_ascii=False),flush=True)
 assert_semantic(sem)
 print('NUMERIC',check_numbers(r('teaching.examples')))
 assert r("new Set(teaching.recap.flat()).size===147")
 assert r("[29,31,36,44,47].every(i=>!"+json.dumps(sem['map'])+".some(([id])=>id===i))")
 check(1,not any(x['bad'] for x in result) and r("TarazMath.inline('`عملکرد = f(توانایی × انگیزش × فرصت)`').includes('mtext')"),[x['bad'] for x in result if x['bad']])
 check(2,not any(x['bar'] for x in result),'no title pipes')
 check(3,not any(x['broken'] for x in result),'numbered headings')
 check(4,not any(x['mathMissing'] for x in result),sum(x['math'] for x in result))
 check(5,r("""()=>{const f=TarazMath.inline;return f('`(CA - Inv) / CL`').includes('mfrac')&&formatSolution(byId['1404-206'].solution).includes('mfrac')&&disputeWarning(byId['1405-162']).includes('mfrac')&&disputeWarning(byId['1405-158']).includes('msqrt')&&!f('1403/12/01').includes('mfrac')}"""),'fractions, notes, dates')
 check(6,not any(x['star'] or x['raw'] for x in result) and r("""!formatSolution(byId['1395-59'].solution).includes('Eها')&&[...readings.values()].every(a=>!a.lines.map(cleanText).join('').includes('•'))"""),'alt, superscripts, reading')
 check(7,r(r"""Q.every(q=>!/[∗*_^⁰¹²³⁴⁵⁶⁷⁸⁹₀-₉]/.test(ankiText(q.solution)))"""),'1720 plain solutions')
 check(8,all(x['opening'] for x in result),len(result))
 check(9,r("""[...Q.map(q=>q.solution),JSON.stringify(L),JSON.stringify(NOTES)].every(t=>codes(t).every(k=>meaning(null,k)))""") and not any(x['missing'] or x['glossary'] or x['firstMissing'] for x in result),sum(x['terms'] for x in result))
 check(10,all(x['closing']==3 for x in result),'49 x 3')
 check(11,result[46]['passages']==4 and result[46]['right']==16 and r("!tips.get('tip46-0').front.includes('Paragraph')"),'4 paragraphs, 16 questions')
 check(12,sum(x['right'] for x in result)==sum(x['ex'] for x in result)==332,'332')
 check(13,all(result[i]['deep']>=220 for i in [31,28,29,34,37,36,26,33,30]),[x['deep'] for x in result if x['deep']])
 check(14,not any(x['bold'] for x in result),'balanced headings')
 m=json.loads((root/'offline-list.json').read_bytes())
 check(15,all(not path.startswith(('delivery/','tests/')) and hashlib.sha256((root/path).read_bytes()).hexdigest()==h for path,h in m['files'].items()),len(m['files']))
 r("""()=>{u.stars['1405-56']=true;u.stars['1395-64']=true;saveAnswer(byId['1395-64'],1)}""")
 with p.expect_download() as dl:r("anki()")
 t=dl.value.path().read_text(encoding='utf8')
 check(16,'1405-56' not in t and '1395-64' in t and not re.search(r'[∗*_^]',t),'Anki 1405-56 blocked')
 check(17,r("""()=>{let x=null,d=Date.parse('2022-11-29');[0,0,1,3,8,21].forEach((t,i)=>{d+=86400000*t;x=fsrsStep(x,i?3:1,new Date(d).toISOString().slice(0,10))});return Math.abs(x.s-53.62691)<1e-4&&Math.abs(x.d-6.3574867)<1e-4}"""),'py-fsrs')
 check(18,r("""()=>{u=restoreData({});u.goal=4;enrollTips();for(const t of tips.keys())u.recalls[t].due=today();return agenda().length===53&&datedQueue().filter(x=>x.scheduled>today()).length===49}"""),'53 stable IDs, 49 deferred')
 check(19,r("""()=>{u.goal=10;const days=futureDays(),blocks=days.flatMap(x=>x.blocks);return days.length===14&&blocks.every(x=>x.why)&&new Set(blocks.map(b=>b.kind)).size===3&&days.every(d=>d.blocks.reduce((s,b)=>s+b.ids.length,0)<=d.capacity)}"""),'14 days, three activity types')
 check(20,'امتیاز تمرین' not in (root/'lib/coach.js').read_text(encoding='utf8') and '۲۴۰۰' not in (root/'lib/coach.js').read_text(encoding='utf8') and r("!('lo' in coachEvidence())"),'percentage only')
 go('formulas')
 check(21,r("""()=>{const find=v=>{$('#eqSearch').value=v;filterFormulas();return $('#eqResults').innerText};return document.querySelectorAll('.eqCard').length===12&&find('آمار')===find('امار')&&!!$('.eqCard')}"""),'normalized and 12 per batch')
 assert r("""()=>{resetFormulas();let n=0;while($('#moreEquations')&&n++<12)$('#moreEquations').click();return document.querySelectorAll('.eqCard .meaning').length===116&&[...document.querySelectorAll('.eqCard .meaning')].every(x=>x.lastElementChild.textContent.length>15)}"""),'116 legends'
 go('unit/8')
 check(22,r("""()=>{const rgb=v=>v.match(/[\\d.]+/g).slice(0,3).map(x=>x/255).map(t=>t<=.04045?t/12.92:((t+.055)/1.055)**2.4).reduce((a,x,i)=>a+x*[.2126,.7152,.0722][i],.05);return rgb(getComputedStyle($('.eqHead')).backgroundColor)/rgb(getComputedStyle($('.eqHead b')).color)>4.5}"""),'unit 8 contrast')
 go('unit/15')
 assert r("""[...document.querySelectorAll('.unitBody .tm')].some(n=>n.dataset.expr.includes('توانایی')&&n.dataset.expr.includes('فرصت')&&n.querySelector('mtext'))"""),'unit 15 actual formula'
 r("start(['1405-56','1405-162'],15,'آزمون کنترل');begin()")
 p.wait_for_function("page==='test'")
 assert not p.locator('.dispute').count()
 r("move(1);pick(2);finish()")
 p.wait_for_function("page==='result'")
 last=r('u.history[0].id')
 assert r("""()=>{window.print=()=>{};printExam(u.history[0].id,true);const list=document.querySelectorAll('#printArea .dispute');return list.length===1&&list[0].dataset.original===NOTES['1405-162']}"""),'print only answered notes'
 go('answers/'+last)
 assert not p.locator('.dispute').count()
 r("flashStart(5,0)")
 p.wait_for_function("page==='flash'")
 targets=[]
 faults=[]
 for width in [340,1366]:
  p.set_viewport_size(dict(width=width,height=900))
  for dark in [False,True]:
   r('d=>{u.dark=d;save()}',dark)
   for s in ['home','book','formulas','unit/8','lesson/5/0','practice/1405-56','bank','exam','review','weekly','planner','stats','mastery','mistakes','sources','session/review','flash','test','result/'+last,'answers/'+last]:
    if s=='test':
     r("start(['1405-56','1405-162'],15,'آزمون کنترل');begin()")
     p.wait_for_function("page==='test'")
    go(s)
    if s=='formulas':assert p.locator('.eqCard math').count()>0
    data=r("""()=>{const buttons=[...document.querySelectorAll('button')].filter(x=>x.offsetWidth);return [document.querySelectorAll('main h1').length,document.documentElement.scrollWidth-innerWidth,buttons.filter(x=>!x.textContent.trim()&&!x.getAttribute('aria-label')&&!x.title).length,buttons.filter(x=>x.offsetWidth<40||x.offsetHeight<40).map(x=>x.className).slice(0,5)]}""")
    measured=r((root/'tests/targets.js').read_text(encoding='utf8'))
    targets.append(measured['n'])
    if measured['hits'] or measured['over']>0 or measured['s']:faults.append((width,dark,s,measured))
    if data[0]!=1 or data[1]>1 or data[2] or data[3]:faults.append((width,dark,s,data))
    if s=='test':
     r("finish()")
     p.wait_for_function("page==='result'")
    if s in ['formulas','home','unit/8'] and os.getenv('DELIVERY_SHOTS'):
     r('document.fonts.ready');p.wait_for_timeout(150)
     p.screenshot(path=str(Path(os.environ['DELIVERY_SHOTS'])/f'{s.replace("/","-")}-{width}-{"dark" if dark else "light"}.png'))
 print('TOUCH',len(targets),sum(targets),flush=True)
 check(23,not faults,faults)
 go('exam')
 check(24,'سابقهٔ متفاوت' in p.inner_text('main') and r("""()=>{const m=mockPaper(0,'test');return m.ids.length===150&&m.t===150&&m.ids.every(id=>!Object.hasOwn(NOTES,id))}"""),'seed dependency and clean mock')
 go('home')
 for width in [170,340,390,1366]:
  p.set_viewport_size(dict(width=width,height=820))
  assert r("""()=>{toast('پیام آزمایشی');const t=$('#toast'),n=$('#nav');return t.getBoundingClientRect().bottom<=n.getBoundingClientRect().top&&getComputedStyle(t).pointerEvents==='none'&&[...n.children].every(b=>b.offsetWidth>=40&&b.offsetHeight>=40)}"""),width
 print('PASS toast clearance and navigation targets at 170,340,390,1366')
 extra=scenarios(b,root)
 print('FLOW',json.dumps(extra,ensure_ascii=False),flush=True)
 assert_flows(extra)
 print('PASS device, manual override, bank, refresh, exam, Anki, plan, history')
 assert not errors,errors
 b.close()
