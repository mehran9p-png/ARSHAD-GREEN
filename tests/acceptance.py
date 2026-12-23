"""Browser scenarios shared by the acceptance suite and the comparison audit."""
from pathlib import Path
import json
def scenarios(browser,root):
 p=browser.new_page(viewport=dict(width=340,height=850),reduced_motion="reduce",color_scheme="dark",offline=True)
 p.add_init_script("localStorage.setItem('taraz-intro-v1','1')")
 errors=[]
 p.on('pageerror',lambda e:errors.append(str(e)))
 url=(root/'index.html').as_uri()
 p.goto(url+'#formulas')
 r=p.evaluate
 def route(s):
  r("v=>go(...v.split('/'))",s)
  p.wait_for_function('s=>page===s',arg=s.split('/')[0])
  p.wait_for_timeout(180)
 a={}
 def dark():return r("document.documentElement.classList.contains('dark')")
 a['deviceDark']=dark()
 p.emulate_media(color_scheme='light')
 p.wait_for_function("!document.documentElement.classList.contains('dark')")
 a['deviceLight']=not dark()
 p.locator('[aria-label="تغییر پوسته"]').click()
 p.reload()
 a['manual']=dark()
 def lookup():
  return r("()=>[$('#eqSearch').value,$('#eqCourse').value,$('#eqResults').childElementCount,scrollY]")
 def back(key):
  r("scrollTo(0,420)")
  p.wait_for_timeout(300)
  before=lookup()
  r("$('#eqResults button[onclick*=\"go(\"]').click()")
  p.wait_for_function("page==='unit'")
  p.wait_for_timeout(300)
  p.go_back()
  p.wait_for_function("page==='formulas'")
  p.wait_for_timeout(450)
  a[key]=[before,lookup()]
 p.fill('#eqSearch','FV')
 p.select_option('#eqCourse',label='مدیریت مالی')
 back('FV')
 r("resetFormulas();$('#moreEquations').click();$('#moreEquations').click()")
 back('batches')
 route('bank')
 p.select_option('#type','new')
 a['pool']=[r('pool.length')]
 r("move(pool.findIndex(x=>x.id==='1405-56'));pick(1)")
 a['pool'].append(r('pool.length'))
 a['feedback']=r("!!$('#answerStatus')")
 route('exam/filtered')
 a['omitted']=r("examIds.length===1719&&!examIds.includes('1405-56')")
 route('bank')
 p.select_option('#year','1404')
 p.select_option('#type','new')
 saved=r('pool.map(q=>q.id)')
 route('exam/filtered')
 p.reload()
 a['filtered']=r("examIds") == saved and len(saved)>0
 route('practice/1405-56')
 p.go_back()
 p.wait_for_function("page==='exam'")
 assert r('examIds')==saved
 p.reload()
 assert r('examIds')==saved
 route('bank')
 p.select_option('#year','1404')
 p.select_option('#type','new')
 p.reload()
 a['bank']=r("f.mode==='new'&&f.y===1404") and saved==r('pool.map(q=>q.id)')
 r("()=>{f.y=0;f.mode='star';u.stars['1405-56']=true;render()}")
 assert r("pool.length===1 && pool[0].id==='1405-56'")
 p.locator('#star').click()
 assert r("pool.length===0 && !$('#star') && $('#matchCount').textContent.startsWith('۰')")
 r("()=>{f.mode='note';u.notes['1405-56']='sample';render()}")
 assert r("pool.length===1 && pool[0].id==='1405-56'")
 r("note('1405-56')")
 p.fill('#memo','')
 r("storeNote('1405-56')")
 assert r("pool.length===0 && !$('#star') && $('#matchCount').textContent.startsWith('۰')")
 print('PASS back to filtered exam, last bookmark and last note removed')
 r("start(['1405-56','1405-162'],15,'مرور');begin()")
 p.wait_for_function("page==='test'")
 r('pick(2)')
 p.reload()
 a['exam']=r("page==='test'&&u.exam.ans['1405-56']===2&&pool.length===2")
 r('finish()')
 p.wait_for_function("page==='result'")
 r("localStorage.clear();sessionStorage.clear();localStorage.setItem('taraz-intro-v1','1')")
 p.goto(url+'#practice/1405-56')
 p.reload()
 p.wait_for_function("page==='practice'")
 r("pick(byId['1405-56'].keyOption%4+1)")
 route('planner')
 p.fill('#target',r("new Date(Date.parse(today())+86400000).toISOString().slice(0,10)"))
 p.fill('#goal','1')
 p.locator('[onclick="saveGoal()"]').click()
 for key in ['fixed','weekly']:
  if key=='weekly':
   p.locator('#useWeek').check()
   p.locator('[onclick="saveGoal()"]').click()
  a[key]=r("""()=>[daysLeft(),dailyLimit(),pathDone(),Object.keys(u.ans).length,isWrong(byId['1405-56']),workload().available,getPlan(daysLeft()).reduce((s,t)=>s+t.suggested,0),root.innerText.includes('همهٔ پاسخ‌های ثبت‌شده درست‌اند'),root.innerText.includes('سهم تازه‌ای باقی نمانده')]""")
 r("""()=>{u=restoreData({});for(const id in NOTES)u.stars[id]=true;u.stars['1405-56']=true;u.stars['1395-64']=true;saveAnswer(byId['1395-64'],1)}""")
 def export():
  with p.expect_download() as dl:r("anki()")
  return dl.value.path().read_text(encoding='utf8')
 t=export()
 a['hidden']=r("t=>Object.keys(NOTES).every(id=>!t.includes(id+' · '))&&!t.includes('1405-56')",t)
 r("()=>{for(const id in NOTES)saveAnswer(byId[id],1)}")
 t=export()
 a['ankiNotes']=r("""t=>Object.keys(NOTES).filter(id=>t.split('\\n').some(row=>row.startsWith(id+' · ')&&row.includes(ankiText(NOTES[id])))).length""",t)
 a['errors']=errors
 p.close()
 return a

def assert_flows(a):
 assert a['deviceDark'] and a['deviceLight'] and a['manual'],a
 for k in ['FV','batches']:
  x,y=a[k]
  assert x[:3]==y[:3] and x[3]>0 and abs(x[3]-y[3])<=2,(x,y)
 assert a['FV'][0][0]=='FV' and a['FV'][0][1] and a['batches'][0][2]==36
 assert a['pool']==[1720,1719] and all(a[k] for k in ('feedback','omitted','filtered','bank','exam','hidden'))
 assert a['ankiNotes']==116 and not a['errors']
 for k in ['fixed','weekly']:assert a[k]==[1,1,1,1,True,0,0,False,True],a[k]

def assert_semantic(s):
 assert [x['sections'] for x in s['scans'].values()]==[49,1720,116,116]
 assert all(not x['wrong'] and not x['pairs'] for x in s['scans'].values())
 for k in ('bad','thousands','fa','prose','slashes','comb','prime','star','checks','map'):assert not s[k],(k,s[k])
 assert s['rho']==['σB/(σA+σB)']*3 and s['condition'] and s['ni']==1
 assert s['passages']==16 and s['recap']==147 and s['bold']==4 and s['pe']
 assert len(s['words'])==9 and min(s['words'].values())>=220
 a=s['aliases']
 assert a['FV']==a['ارزش آینده'] and len(a['FV'])==3
 assert a['DFL']==a['درجهٔ اهرم مالی'] and len(a['DFL'])==1
 assert a['آمار']==a['امار'] and not a['نسبت آنی']

def check_numbers(examples):
 import ast,operator,math,re
 ops={ast.Add:operator.add,ast.Sub:operator.sub,ast.Mult:operator.mul,ast.Div:operator.truediv}
 def value(t):
  if isinstance(t,ast.Constant) and type(t.value) in (float,int):return t.value
  if isinstance(t,ast.UnaryOp) and isinstance(t.op,ast.USub):return -value(t.operand)
  if isinstance(t,ast.BinOp):return ops[type(t.op)](value(t.left),value(t.right))
  raise ValueError(t)
 assert set(examples)==set('26 28 29 30 31 33 34 36 37'.split())
 count=0
 for key,x in examples.items():
  assert x['trap'] and x['problem']
  for steps in (x['first'],x['second']):
   assert len(steps)>=3
   for step in steps:
    expr=re.findall(r'`([^`]+)`',step)
    assert expr,(key,step)
    for part in expr:
     left,sign,right=re.split(r'\s*([=≈])\s*',part.replace('−','-').replace('×','*'))
     n=math.sqrt(float(left[1:])) if left.startswith('√') else value(ast.parse(left,mode='eval').body)
     tol=.5*10**(-len(right.split('.')[1])) if sign=='≈' else 1e-8
     assert abs(n-float(right))<=tol,(key,part,n)
     count+=1
 return count
