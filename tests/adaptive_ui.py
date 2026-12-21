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
 p.locator('#useWeek').check()
 for i in range(7):
  p.fill('#wh%d'%i,'0')
  p.fill('#wm%d'%i,'21')
 p.fill('#goal','20')
 p.fill('#target',r("new Date(calendarStart(7)).toLocaleDateString('sv-SE')"))
 p.locator('[onclick="saveGoal()"]').click()
 assert r("dailyLimit()===7&&workload().available===49&&workload().short===1720")
 p.locator('.routePanel .btn').first.click()
 p.wait_for_selector('.readingBlock')
 unit=r('activeStep.unit')
 assert r('activeStep.lines.length>0')
 p.locator('.readingBlock .btn').click()
 assert r("Object.keys(u.readings).length===1&&Object.keys(u.recalls).length>=1")
 goto('review')
 p.locator('[onclick="addAllTips()"]').click()
 assert r('Object.keys(u.recalls).length===53')
 r("u.recalls['tip0-0'].due=today();save()")
 goto('session/review')
 p.locator('.memory .btn').first.click()
 assert p.locator('.ratings button').count()==4
 p.locator('.ratings button').last.click()
 assert r("u.recalls['tip0-0'].fsrs.grade===4")
 goto('practice/1405-42')
 r("pick(answer(pool[0])%4+1);u.reviews[pool[0].id].due=today();save()")
 goto('session/review')
 r("pick(answer(pool[0]))")
 p.locator('.ratings button').nth(1).click()
 assert r("u.reviews['1405-42'].fsrs.grade===2")
 print('PASS weekly inputs, offline reading, key-point and question grades in existing queue')
 goto('exam')
 p.fill('#mockSeed','test-117')
 p.locator('.mockControls button').first.click()
 assert p.locator('dialog .mockList li').count()==8
 ids=r('pending.ids')
 p.locator('dialog .btn').click();p.wait_for_selector('#timer')
 assert r("u.exam.seed==='test-117'&&u.exam.ids.every(id=>!Object.hasOwn(NOTES,id))")
 r("pick(2);move(1);finish()")
 p.wait_for_function("page==='result'")
 assert p.locator('main .mockList li').count()==8
 assert r("!!u.history[0].spent&&u.history[0].ids.length===150")
 assert 'تخمین رتبه بدون دادهٔ واقعی ممکن نیست' in p.inner_text('main')
 p.get_by_text('تکرار همین دفترچه',exact=True).click()
 assert r('pending.ids')==ids and r('pending.repeats')==150
 r('modal.close()')
 goto('stats')
 with p.expect_download() as result:r('backup()')
 raw=result.value.path().read_bytes()
 record=json.loads(raw)
 assert record['version']==3 and record['weekMinutes']==[21]*7
 p.once('dialog',lambda d:d.accept());p.locator('.resetProgress').click()
 p.once('dialog',lambda d:d.accept())
 p.locator('input[type=file]').set_input_files(dict(name='backup.json',mimeType='application/json',buffer=raw))
 p.wait_for_function("u.history.length===1")
 assert r('JSON.parse(JSON.stringify(u))')==record
 goto('exam')
 p.fill('#mockSeed','test-117')
 p.locator('.mockControls button').first.click()
 assert r('pending.ids')==ids and r('pending.repeats')==150
 assert not errors,errors
 print('PASS 8 repeat disclosures, seed replay after progress change, exact v3 restore including FSRS/calendar/reading/seed; no external requests')
 r("modal.close();const recent=u.history[0];recent.end=Date.now()-200;recent.id=String(recent.end-recent.t*60000);recent.finished=Date.now();save();history.replaceState(null,'','#test')")
 p.reload();p.wait_for_function("page==='result'&&!u.exam")
 assert r("location.hash==='#result/'+u.history[0].id&&u.history.length===1")
 assert not errors,errors
 print('PASS recovery of stale #test immediately after timeout with exactly one result')
 b.close()
server.shutdown()
