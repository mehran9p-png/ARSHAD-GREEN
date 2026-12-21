"""Real HTTP subpath, temporary 503, verified cache, network cut, exam clocks and offline math.
Set TARAZ_OLD_ROOT to additionally exercise a staging upgrade in the same browser."""
import hashlib, json, os, shutil,threading
from pathlib import Path
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from playwright.sync_api import sync_playwright
from tempfile import TemporaryDirectory
root=Path(__file__).resolve().parents[1]
manifest=json.loads((root/'offline-list.json').read_text())
assert manifest['size']-48551902<=1000000
for file,h in manifest['files'].items():
 assert hashlib.sha256((root/file).read_bytes()).hexdigest()==h
assert set(['math.css','math.js','math.ttf','math-license.txt'])<=set(manifest['files'])
assert all(not k.startswith(('tests/','delivery/')) for k in manifest['files'])
errors=[]
with TemporaryDirectory() as d,sync_playwright() as pw:
 site=Path(d)/'ARSHAD-GREEN'
 previous=os.getenv('TARAZ_OLD_ROOT')
 shutil.copytree(previous or root,site)
 attempts=[]
 class Local(SimpleHTTPRequestHandler):
  def __init__(self,*a,**kw):super().__init__(*a,directory=d,**kw)
  def log_message(self,*args):pass
  def do_GET(self):
   if self.path.endswith('/math-license.txt'):
    attempts.append(1)
    if len(attempts)==1:return self.send_error(503)
   return super().do_GET()
 server=ThreadingHTTPServer(('127.0.0.1',0),Local)
 threading.Thread(target=server.serve_forever,daemon=True).start()
 url='http://127.0.0.1:%d/ARSHAD-GREEN/'%server.server_port
 b=pw.chromium.launch(executable_path=shutil.which('chromium'),args=['--no-sandbox'])
 c=b.new_context(viewport={'width':340,'height':840},reduced_motion='reduce')
 p=c.new_page();r=p.evaluate
 p.on('pageerror',lambda e:errors.append(str(e)))
 p.on('request',lambda req:None if req.url.startswith((url,'blob:','data:')) else errors.append(req.url))
 p.add_init_script("localStorage.setItem('taraz-intro-v1','1')")
 p.goto(url+'#unit/25')
 p.wait_for_function("$('#offlineInfo').dataset.ready",timeout=110000)
 if previous:
  assert r("$('#offlineInfo').dataset.ready")== '76518c8b1570'
  r("u.notes['l5-0']='آزمایش';save()")
  before=r('JSON.stringify(u)')
  shutil.copytree(root,site,dirs_exist_ok=True)
  r("async()=>{const reg=await navigator.serviceWorker.ready;await reg.update()}")
  p.wait_for_function("async()=>!!(await navigator.serviceWorker.ready).waiting",timeout=120000)
  assert r("$('#offlineInfo').dataset.ready")=='76518c8b1570'
  p.once('dialog',lambda d:d.accept())
  with p.expect_navigation():p.locator('#applyRelease').click()
  p.wait_for_function("v=>$('#offlineInfo').dataset.ready===v",arg=manifest['version'],timeout=60000)
  assert r("JSON.stringify(u)")==before
  print('PASS live baseline -> new worker with explicit acceptance, all progress bytes preserved')
 assert r("$('#offlineInfo').dataset.ready")==manifest['version'] and len(attempts)>=2
 print('PASS offline ready after transient 503, validated',len(manifest['files']),'assets',manifest['size'],'bytes')
 c.set_offline(True)
 p.reload()
 p.wait_for_function("$('#offlineInfo').dataset.ready",timeout=15000)
 assert r("$('#offlineInfo').dataset.ready")==manifest['version']
 assert r("""async()=>{await document.fonts.ready;return [...document.fonts].some(f=>f.family==='TarazMath'&&f.status==='loaded')&&!!document.querySelector('.relation msup mfrac')&&document.documentElement.scrollWidth<=340}""")
 p.goto(url+'#unit/9');p.wait_for_selector('mtable',state='attached')
 assert r("document.querySelectorAll('mtable').length>5")
 print('PASS offline mobile, local font, real fractions and matrices after reload')
 p.goto(url+'#exam');p.wait_for_selector('#mockPreview')
 assert '۱۵۰ سؤال · ۱۵۰ دقیقه' in p.inner_text('#mockPreview')
 for year in (1402,1403,1404,1405):
  assert r("""y=>{startYear(y);const a=[pending.t,yearInfo[y].minutes,mockPaper(y).t,pending.ids.length===countYear(y),modal.innerText.includes('۱۵۰ دقیقه')];modal.close();return a}""",year)==[150,150,150,True,True]
 r('prepareMock()')
 assert r("""[pending.ids.length,pending.t,pending.ids.every(id=>!Object.hasOwn(NOTES,id)),modal.innerText.includes('۱۵۰ سؤال در ۱۵۰ دقیقه')]""")==[150,150,True,True]
 r("begin()");p.wait_for_selector('#timer')
 assert r("u.exam.end-Number(u.exam.id)") == 9000000
 end=r("u.exam.end")
 p.reload();p.wait_for_selector('#timer');assert r("u.exam.end")==end
 assert r("u.exam.t===150&&u.exam.ids.length===150&&u.exam.simulation==='mix'")
 print('PASS 1402–05 annual previews, annual and mock starts, 150 eligible questions, 9,000,000 ms, deadline preserved')
 assert not errors,errors
 b.close()
 server.shutdown()
