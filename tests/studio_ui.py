"""Exercise the v3 fields and user flows through the real interface."""
import json,shutil,threading
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
from playwright.sync_api import sync_playwright
class Local(SimpleHTTPRequestHandler):
 def __init__(self,*a,**kw):super().__init__(*a,directory=str(Path(__file__).resolve().parents[1]),**kw)
 def log_message(self,*args):pass
server=ThreadingHTTPServer(('127.0.0.1',0),Local)
threading.Thread(target=server.serve_forever,daemon=True).start()
url='http://127.0.0.1:%d/'%server.server_port
errors=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=shutil.which('chromium'),args=['--no-sandbox'])
 p=b.new_page(viewport={'width':340,'height':815},locale='fa-IR',timezone_id='Asia/Tehran')
 p.on('pageerror',lambda e:errors.append(str(e)))
 p.on('request',lambda req:None if req.url.startswith((url,'blob:','data:')) else errors.append(req.url))
 p.add_init_script("localStorage.setItem('taraz-intro-v1','1')")
 p.goto(url+'#planner')
 p.wait_for_function("$('#offlineInfo').dataset.ready",timeout=120000)
 p.context.set_offline(True)
 r=p.evaluate
 def goto(path):
  r("path=>go(...path.split('/'))",path)
  p.wait_for_function('x=>x===page',arg=path.split('/')[0])
  assert r('document.documentElement.scrollWidth<=innerWidth+1')
 p.fill('#hours','1');p.fill('#minutes','3');p.fill('#goal','40');p.fill('#weeklyGoal','132')
 p.fill('#target',r("new Date(calendarStart(10)).toLocaleDateString('sv-SE')"))
 p.locator('[onclick="saveGoal()"]').click()
 assert r('u.minutes===63&&weekGoal()===132&&pathList().length===21&&workload().short===1559&&workload().reading===49')
 goto('unit/48')
 p.locator('#guide5 .memoryTag input').first.check()
 assert r("u.recalls['tip48-0'].stage===0")
 r("u.recalls['tip48-0'].due=today();save()")
 goto('session/review')
 assert r("activeStep.id==='tip48-0'&&$('#memoryBack').hidden")
 p.locator('.memory .btn').first.click()
 p.locator('#memoryBack .btn').click()
 assert r("u.recalls['tip48-0'].stage===1&&weekData().n===1")
 goto('weekly');p.reload();p.wait_for_selector('.weekBox')
 assert r('weekData().n===1&&weekGoal()===132')
 goto('practice/1405-42');goto('stats')
 with p.expect_download() as result:r('backup()')
 raw=result.value.path().read_bytes()
 record=json.loads(raw)
 assert record['version']==3 and record['seenQuestions']['1405-42']
 p.once('dialog',lambda d:d.accept());p.locator('.resetProgress').click()
 p.once('dialog',lambda d:d.accept())
 p.locator('input[type=file]').set_input_files(dict(name='backup.json',mimeType='application/json',buffer=raw))
 p.wait_for_function("u.weeklyGoal===132")
 assert r('JSON.parse(JSON.stringify(u))')==record
 print('PASS offline 63 minutes, 21 slots, 1559 deficit, tip48-0 1 to 4 days, weekly goal 132, exact v3 file round-trip')
 goto('exam');p.locator('.mockControls button').click()
 assert 'تکراری' in p.inner_text('dialog')
 p.locator('dialog .btn').click();p.wait_for_selector('#timer')
 assert r("u.exam.ids.every(id=>!Object.hasOwn(NOTES,id))&&u.exam.ids.length===150")
 assert r("!document.getAnimations().filter(a=>a.playState==='running').length")
 r("pick(answer(pool[0]));move(1);finish()");p.wait_for_function("page==='result'")
 assert 'دادهٔ کافی' in p.inner_text('main')
 assert r("u.history[0].ids.length===150&&u.history[0].confidence!=null")
 assert not errors,errors
 print('PASS no external requests, timed exam motion off, 150 clean questions, low-evidence range suppressed')
 b.close()
server.shutdown()
