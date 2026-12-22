"""Integrated study, spaced review, and full paper simulation. No writes to site files."""
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from threading import Thread
from pathlib import Path
import shutil,os,json,hashlib
from playwright.sync_api import sync_playwright
base=Path(__file__).resolve().parents[1]
# Frozen content from the release preceding the study system (d92ca31).
frozen={
    'data/bank.json': '73bf41e103754a3fa2b4abebf56a1501a816a3fcd0f93859a1bd1d49f9759c42',
    'bank.js': 'a176d1a6233627f232d0818cdb653b87be7ced6a8b456b09ac61ff2efc46a7a9',
    'data/key.sha256': '0df264f41d793de4e922ee2f754eb6330430623887432465fa7f016f254e275a',
    'data/notes.json': '2377ad6f3c2fa5a7c5e53e86adefcd8e157737f1334bc77fbb625ce10f46f79a',
    'data/lessons.json': 'b2fc19eee12d0090b27c63779ec05a995817579420fc40b0c79aaee38a065d5c',
    'lessons.js': 'b81add58d3f918997519d4dcef63a0a952f91dc394db79a007ccc5ce991cd768',
}
for name,digest in frozen.items():
 assert hashlib.sha256((base/name).read_bytes()).hexdigest()==digest,name
bank=json.loads((base/'data/bank.json').read_bytes())['Q']
assert len(bank)==1720 and set(row['lessonId'] for row in bank)==set(range(49))
assert len(json.loads((base/'data/notes.json').read_bytes()))==116
assert hashlib.sha256(''.join(f"{row['id']}={row['keyOption']}\n" for row in bank).encode()).hexdigest()=='ebdc9812ec804bb6d3fca3154811c137c6eef60d061f1bc1d23648351481ab92'
print('PASS content, key and solution hashes')
class Handler(SimpleHTTPRequestHandler):
 def __init__(self,*a,**k):super().__init__(*a,directory=str(base),**k)
 def log_message(self,*args):pass
server=ThreadingHTTPServer(('127.0.0.1',0),Handler)
Thread(target=server.serve_forever,daemon=True).start()
url='http://127.0.0.1:%d/'%server.server_port
errors=[]
with sync_playwright() as pw:
 browser=pw.chromium.launch(executable_path=os.getenv('CHROMIUM') or shutil.which('chromium'),args=['--no-sandbox'])
 c=browser.new_context(viewport={'width':340,'height':820},locale='fa-IR',timezone_id='Asia/Tehran',reduced_motion='reduce')
 c.add_init_script("localStorage.setItem('taraz-intro-v1','1')")
 p=c.new_page()
 p.on('pageerror',lambda e:errors.append(str(e)))
 p.on('console',lambda m:errors.append(m.text) if m.type=='error' else None)
 p.set_default_timeout(10000)
 p.goto(url)
 r=p.evaluate
 def view(name):
  p.wait_for_function('page==="'+name+'"')
  assert r('document.documentElement.scrollWidth<=innerWidth+1'),name
  assert not errors,errors
 def route(name):
  r("x=>go(...x.split('/'))",name);view(name.split('/')[0])
 def tap(sel):p.locator(sel).first.click()
 def snap(name):
  if os.getenv('PATH_SHOTS'):p.screenshot(path=os.environ['PATH_SHOTS']+'/'+name+'.png')
 view('home')
 assert r("[...prompts.values()].filter(p=>p.type==='تمرین درسنامه').length===332")
 assert r("prompts.size===536&&[...prompts.values()].every(a=>a.front&&a.back)")
 assert r("years.every(y=>{let m=mockPaper(y);return m.ids.length===countYear(y)&&m.t===yearInfo[y].minutes&&m.ids.every(id=>byId[id].y===y)})")
 assert r("""Array.from({length:10},()=>mockPaper(0)).every(e=>new Set(e.ids).size===150&&e.t===150&&
 mockParts(e).every(g=>g.ids.every(id=>!Object.hasOwn(NOTES,id))&&g.ids.every((id,i)=>i===0||e.ids[g.i+i]===id)&&g.ids.length===Q.filter(q=>q.y===1405&&q.s===g.s).length))""")
 print('PASS 536 prompt references, 11 complete annual exams, 10 mixed papers with 8 contiguous dispute-free blocks')
 r("u.goal=4;save();render()")
 tap('.landscape .btn');view('session')
 path=r('u.dayPath.items')
 assert len(set(path))==4 and path[0].startswith('rec')
 assert not p.locator('#memoryBack').is_visible()
 tap('.memory .btn');tap('#memoryBack .btn')
 assert r('pathDone()===1&&activeStep.id===u.dayPath.items[1]')
 p.reload();view('session')
 assert r('u.dayPath.items')==path and r('activeStep.id')==path[1]
 r('setConfidence("sure");pick(answer(pool[0]))')
 assert r("pathDone()===2&&document.querySelectorAll('.option:disabled').length===4")
 tap('.stepActions button');r("pick(answer(pool[0])%4+1)");tap('.stepActions button')
 r("setConfidence('guess');pick(answer(pool[0]))");tap('.stepActions button')
 assert r("pathDone()===4&&pathLeft()===0&&pathList().length===0&&Object.keys(u.reviews).length===2")
 print('PASS day plan saved order, reload, correct, wrong and guess, unique daily credit')
 route('unit/13');tap('.tryIt summary');tap('.tryIt input')
 assert r('Object.keys(u.recalls).length===2')
 tap('.tryIt input');assert r('Object.keys(u.recalls).length===1')
 tap('#guide6 .selfCheck summary');tap('#guide6 .selfCheck .memoryTag input')
 assert r('Object.keys(u.recalls).length===2')
 r("""u.cards['5-0-0']={level:0,date:calendarStart(0)};
 window.ref=Object.keys(u.recalls).find(id=>id.startsWith('rec13-'));
 u.recalls[ref].due=today();window.item=Object.keys(u.reviews)[0];u.reviews[item].due=today();save()""")
 route('review');snap('review')
 assert r('dueIDs().length')==3
 tap('.routePanel .btn');view('session')
 for n in (3,2,1):
  assert r('dueIDs().length')==n
  if r('!!activeStep.q'):
   r("setConfidence('sure');pick(answer(pool[0]))");tap('.stepActions button')
  else:
   tap('.memory .btn');tap('#memoryBack .btn')
 assert r("!dueIDs().length&&u.recalls[ref].stage===1&&u.cards['5-0-0'].level===1&&u.reviews[item].stage===1")
 print('PASS unified queue, enrollment, removal, correct adaptive advance for each source')
 r("u.dark=true;save()")
 route('exam');snap('exam');tap('.mockControls button');tap('dialog .btn');view('test')
 assert r("!!u.exam.simulation&&!u.exam.helpers&&!document.querySelector('.solution')")
 r("pick(1);mark(pool[0].id);mockJump(false)")
 end=r('u.exam.end')
 assert r('idx===1')
 p.reload();view('test')
 assert r("u.exam.end") == end and r("u.exam.ans[pool[0].id]===1&&idx===1")
 r("go('book')");p.wait_for_function("location.hash==='#test'")
 assert r("page==='test'&&!document.querySelector('.unitBody')")
 r('mockJump(true)');assert r('idx===0')
 snap('test')
 with p.expect_download() as save:r("backup()")
 data=json.loads(save.value.path().read_bytes())
 assert data['exam']['simulation']=='mix' and 'dayPath' in data and 'recalls' in data
 r('replaceProgress(restoreData({}));go("stats")');view('stats')
 p.once('dialog',lambda d:d.accept())
 p.locator('input[type=file]').set_input_files(dict(name='v2.json',mimeType='application/json',buffer=json.dumps(data).encode()))
 p.wait_for_function("u.exam?.simulation==='mix'&&page==='test'")
 restored=r('JSON.parse(JSON.stringify(u))')
 for field in ('spent',):
  assert all(restored['exam'][field][k]>=v for k,v in data['exam'][field].items())
  for record in [restored,data]:record['exam'].pop(field)
 assert restored==data
 assert r('u.exam.ids')==data['exam']['ids'] and r('u.exam.end')==end
 r("pick(answer(pool[0]));move(1);pick(answer(pool[1])%4+1);finish()");view('result');snap('result')
 assert r('u.history[0].simulation==="mix"&&Math.abs(mockScore(u.history[0]).value-100*2*(1-1/3)/(25*24))<1e-8')
 assert r("u.history[0].ids.every(id=>u.reviews[id])&&restoreData(JSON.parse(JSON.stringify(u)),true).history[0].simulation==='mix'")
 tap('.routePanel .btn');view('answers')
 assert r('pool.length===150&&!!reviewing')
 print('PASS simulation, no hints, jumping, timed reload, export/import active attempt, 1 correct and 1 incorrect, 148 skipped, weighted grade, review')
 for width in (340,390,1280):
  p.set_viewport_size({'width':width,'height':830})
  for dark in (True,False):
   r('v=>{u.dark=v;save()}',dark)
   for name in ['home','planner','review','session/review','exam','result/'+r('u.history[0].id')]:route(name)
 assert r('''()=>{const original=JSON.parse(JSON.stringify(u)),local=structuredClone(original),remote=structuredClone(original);
 local.recalls["rec0-0"]={stage:0,due:today()};remote.recalls["rec1-0"]={stage:0,due:today()};
 const out=mergeProgress(original,local,remote);
 return !!(out.recalls["rec0-0"]&&out.recalls["rec1-0"]) }''')
 assert r('''()=>{for(const change of [{dayPath:{...u.dayPath,items:['bad']}},{recalls:{'rec200-0':{due:today(),stage:0}}}]){
 try{restoreData({...u,...change},true);return false}catch{} }return true}''')
 print('PASS additive multi-tab merge and strict rejection of invalid references')
 p.wait_for_function("$('#offlineInfo').dataset.ready",timeout=45000)
 c.set_offline(True)
 p.reload();view('result');route('review');route('session/review');route('exam')
 assert not errors,errors
 print('PASS light/dark 340,390,1280, offline reload including post-exam review')
 browser.close()
server.shutdown()
