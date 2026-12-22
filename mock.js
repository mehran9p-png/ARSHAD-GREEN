'use strict';
const composition=[25,15,20,25,20,15,15,15];
function knownQuestions(){
 const ids=new Set([...Object.keys(u.ans),...Object.keys(u.seenQuestions||{})]);
 for(const e of u.history)for(const id of e.ids)ids.add(id);
 return ids;
}
// A seed resolves to the saved order on replay. New papers first allocate
// by unit population, then fill each quota with unseen questions.
function paperRandom(seed){
 let state=2166136261;
 for(const ch of seed)state=Math.imul(state^ch.charCodeAt(0),16777619);
 return ()=>{state=(Math.imul(state,1664525)+1013904223)>>>0;return state/4294967296};
}
function paperDraw(rows,n,rng,known){
 const groups=new Map();
 for(const q of rows){
  if(!groups.has(q.lessonId))groups.set(q.lessonId,{pool:[],quota:0,tie:rng()});
  groups.get(q.lessonId).pool.push(q);
 }
 const units=[...groups.values()];
 for(const g of units){
  g.ideal=g.pool.length*n/rows.length;
  g.pool=g.pool.map(q=>({q,tie:rng()})).sort((a,b)=>Number(known.has(a.q.id))-Number(known.has(b.q.id))||a.tie-b.tie).map(x=>x.q);
 }
 for(let j=0;j<n;j++){
  const available=units.filter(g=>g.quota<g.pool.length);
  const fresh=available.filter(g=>!known.has(g.pool[g.quota].id));
  const group=(fresh.length?fresh:available).sort((a,b)=>(b.ideal-b.quota)-(a.ideal-a.quota)||a.tie-b.tie)[0];
  group.quota++;
 }
 return units.flatMap(g=>g.pool.slice(0,g.quota));
}
function mockPaper(year,seed='',copy=null){
 const template=yearInfo[year||1405];
 if(!template)throw Error('سال نامعتبر');
 const known=knownQuestions();
 let ids=[];
 if(!year){
  seed=String(seed).trim().replace(/[۰-۹]/g,x=>'۰۱۲۳۴۵۶۷۸۹'.indexOf(x)).toLowerCase();
  if(!seed)seed=Date.now().toString(36)+'-'+Math.floor(Math.random()*1e6).toString(36);
  if(!/^[a-z0-9_-]{1,48}$/.test(seed))throw Error('بذر را با حروف لاتین، رقم، خط تیره یا زیرخط وارد کن.');
  const old=copy||u.history.find(e=>e.seed===seed&&e.simulation==='mix');
  if(old){
   if(old.ids.some(id=>Object.hasOwn(NOTES,id))||!composition.every((n,s)=>old.ids.filter(id=>byId[id].s===s).length===n))throw Error('این سابقه با الگوی بدون اختلاف سازگار نیست.');
   ids=old.ids.slice();
  }else{
   const rng=paperRandom(seed);
   for(const [s,n] of composition.entries()){
    const rows=Q.filter(q=>q.s===s&&!Object.hasOwn(NOTES,q.id));
    if(rows.length<n)throw Error('پرسش کافی در بانک وجود ندارد.');
    const selected=paperDraw(rows,n,rng,known).sort((a,b)=>b.y-a.y||a.n-b.n);
    ids.push(...selected.map(q=>q.id));
   }
  }
 }else ids=Q.filter(q=>q.y===year).sort((a,b)=>a.n-b.n).map(q=>q.id);
 const repeatsBySubject=S.map((_,s)=>ids.filter(id=>byId[id].s===s&&known.has(id)).length);
 return {ids,t:year?template.minutes:150,simulation:year?'year':'mix',...(!year?{seed}:{}),repeatsBySubject,repeats:sum(repeatsBySubject),title:year?'دفترچهٔ تاریخی '+fa(year):'کنکور ترکیبی · الگوی ۱۴۰۵'};
}
function repeatTable(e){
 return '<ol class="mockList">'+mockParts(e).map(({title,ids,s})=>'<li><b>'+title+'</b><span>'+fa(ids.length)+' سؤال · '+(e.repeatsBySubject?fa(e.repeatsBySubject[s])+' تکراری':'تکرار ثبت نشده')+'</span></li>').join('')+'</ol>';
}
function seedLine(e){
 return e.seed?'<div class="seedLine">بذر دفترچه <bdi dir="ltr">'+esc(e.seed)+'</bdi></div>':'';
}
function readiness(history){
 const records=history.filter(e=>e.simulation==='mix'&&e.ids.length===150&&e.t===150&&e.repeats!=null&&e.repeats<=30&&Object.keys(e.ans).length>=75&&
  e.ids.every(id=>!Object.hasOwn(NOTES,id))&&composition.every((n,s)=>e.ids.filter(id=>byId[id].s===s).length===n)).sort((a,b)=>b.finished-a.finished);
 const days=new Map();
 for(const e of records){
  const d=localDay(e.finished);
  if(!days.has(d))days.set(d,e);
  if(days.size===5)break;
 }
 const values=[...days.values()].map(e=>mockScore(e).value);
 return values.length>=3?{low:Math.min(...values),high:Math.max(...values),n:values.length}:null;
}
function readinessPanel(at=Infinity){
 const recent=u.history.filter(e=>e.finished<=at&&e.simulation==='mix').sort((a,b)=>b.finished-a.finished);
 const band=readiness(recent);
 return coachDashboard(at)+`<section class="card pad stack space"><h2>دامنهٔ عملکرد در شبیه‌ساز</h2>
 ${band?`<strong>${percent(band.low)} تا ${percent(band.high)} · ${fa(band.n)} روز آزمون</strong>`:'<b>هنوز دادهٔ کافی برای بازه نداریم.</b>'}
 <small>کمترین و بیشترین درصد وزنی از آخرین نوبت معتبر هر روز، در ۳ تا ۵ روز آزمون اخیر. فقط ترکیبی ۱۴۰۵ بدون اختلاف، با حداقل ۷۵ پاسخ و حداکثر ۳۰ تکراریِ قابل شمارش. این بازه عملکرد گذشته را توصیف می‌کند و تضمین نتیجهٔ کنکور نیست.</small>
 ${recent.length?`<details><summary>مرور نتایج ترکیبی اخیر</summary>${recent.slice(0,5).map(e=>`<div class="row wraps timeRow">${link(new Date(e.finished).toLocaleString('fa-IR',{dateStyle:'short',timeStyle:'short'}),`go('result','${e.id}')`)}${percent(mockScore(e).value)}<small>${e.repeats==null?'سابقهٔ تکرار نامعلوم':fa(e.repeats)+' تکراری'}</small></div>`).join('')}</details>`:''}</section>`;
}
function mockPanel(){
 if(u.exam)return '<div class="card pad routePanel">'+btn('ادامهٔ آزمون جاری',"go('test')")+'</div>';
 return '<section class="card pad routePanel mockPanel"><div class="row wraps"><div><small>۸ درس · نمرهٔ منفی یک‌سوم</small><h2>شبیه‌ساز کنکور</h2></div>'+tag('بدون ابزار کمکی')+'</div>'+
 '<p class="sub">بذر تازه با توجه به سابقهٔ سؤال‌های دیده‌شده دفترچه می‌سازد. روی دستگاهی با سابقهٔ متفاوت، سؤال‌ها ممکن است فرق کنند. برای همان ترتیب از تکرار دفترچهٔ ذخیره‌شده استفاده کن.</p><div class="mockControls"><label>بذر اختیاری برای بازتولید<input id="mockSeed" maxlength="48" dir="ltr" placeholder="مثلاً 1405"></label>'+
 btn('بررسی دفترچه '+ic('arrow',16),'prepareMock()')+'</div><div id="mockPreview" aria-live="polite">'+mockInfo(0)+'</div></section>';
}
function mockInfo(y){
 return '<b>'+fa(countYear(y||1405))+' سؤال · '+fa(yearInfo[y||1405].minutes)+' دقیقه</b><p class="sub">'+
 (y?'دفترچهٔ تاریخی کامل است و سؤال‌های محل اختلاف را نیز دارد.':'سهم هر مبحث متناسب با تعداد سؤال معتبر است و اولویت با سؤال تازه است. بذر یکسان با سابقهٔ یکسان همان دفترچه را می‌سازد. دفترچهٔ ثبت‌شده را با بذرش عیناً برگردان. ۱۱۶ سؤال محل اختلاف کنار گذاشته می‌شود.')+'</p>';
}
function mockParts(e){
 return S.map((title,s)=>{
  const ids=e.ids.filter(id=>byId[id].s===s);
  return {s,title,ids,i:e.ids.indexOf(ids[0])};
 }).filter(g=>g.ids.length);
}
function prepareMock(id=null){
 if(u.exam)return go('test');
 const old=id?u.history.find(h=>h.id===id&&h.seed):null;
 try{pending=mockPaper(0,old?.seed||$('#mockSeed')?.value,old)}
 catch(e){pending=null;toast(e.message);return}
 pop('<div class="stack"><div class="row"><h2>'+pending.title+'</h2>'+closeBtn+'</div><strong>'+fa(pending.ids.length)+' سؤال در '+fa(pending.t)+' دقیقه</strong>'+seedLine(pending)+repeatTable(pending)+'<b>'+fa(pending.repeats)+' سؤال تکراری · '+fa(pending.ids.filter(id=>Object.hasOwn(NOTES,id)).length)+' محل اختلاف</b><small>تکراری یعنی قبلاً باز یا پاسخ داده شده، یا در دفترچهٔ آزمون قبلی آمده است. نمایش‌های بدون پاسخ پیش از این نسخه ممکن است ثبت نشده باشند.</small>'+
 '<p>هر سه غلط امتیاز یک درست را کم می‌کند. نزده نمره ندارد. تا تحویل، درسنامه و ابزارها بسته‌اند. بستن صفحه زمان را متوقف نمی‌کند.</p><small>سؤال‌های غلط، نزده، نشان‌دار یا حدسی به مرور می‌روند.</small>'+btn('شروع شبیه‌ساز','begin()')+'</div>');
}
function mockNavigator(e){
 const rows=mockParts(e).map(({s,title,ids,i})=>{
  const answered=ids.filter(id=>e.ans[id]).length;
  return '<option value="'+i+'" '+(byId[e.ids[idx]].s===s?'selected':'')+'>'+title+' · '+fa(answered)+' از '+fa(ids.length)+'</option>';
 }).join('');
 return '<div class="mockJump"><label>رفتن به درس<select onchange="move(+this.value)">'+rows+'</select></label><div class="row wraps">'+
 link('نزدهٔ بعدی','mockJump(false)')+link('نشان بعدی','mockJump(true)')+'</div><small id="paceInfo"></small></div>';
}
function mockJump(flag){
 const e=u.exam;if(!e?.simulation)return;
 for(let n=1;n<=e.ids.length;n++){
  const i=(idx+n)%e.ids.length,id=e.ids[i];
  if(flag?e.flags[id]:!e.ans[id])return move(i);
 }
 toast(flag?'سؤالی نشان نشده است.':'همهٔ سؤال‌ها پاسخ دارند.');
}
function mockPace(e,seconds){
 const el=$('#paceInfo');if(!el)return;
 const left=e.ids.length-Object.keys(e.ans).length;
 el.textContent=left?fa(left)+' نزده · به‌طور میانگین '+fa(Math.floor(seconds/left))+' ثانیه برای هر نزده':'همه پاسخ دارند. نشان‌ها را مرور کن.';
}
function mockScore(e){
 let sum=0,weights=0;
 const groups=mockParts(e).map(g=>{
  const r=score(g.ids.map(id=>byId[id]),e.ans);
  sum+=coef[g.s]*r.p;weights+=coef[g.s];
  return {...g,...r};
 });
 return {value:sum/weights,groups};
}
function mockResult(e){
 if(!e.simulation)return '';
 const {value,groups}=mockScore(e),weak=groups.slice().sort((a,b)=>a.p-b.p)[0];
 const previous=u.history.filter(h=>h.simulation===e.simulation&&h.finished<e.finished&&h.title===e.title).sort((a,b)=>b.finished-a.finished)[0];
 const gap=previous?value-mockScore(previous).value:0;
 const old=previous?mockScore(previous).groups:[];
 const compare=previous?'<details><summary>تغییر درصد به تفکیک درس</summary>'+groups.map(g=>{
  const p=old.find(x=>x.s===g.s);
  return p?'<div class="row wraps timeRow"><b>'+g.title+'</b><span>قبل '+percent(p.p)+' · این بار '+percent(g.p)+'</span></div>':'';
 }).join('')+'</details>':'';
 const needs=e.ids.filter(id=>!e.ans[id]||e.ans[id]!==answer(byId[id])||e.flags[id]||e.confidence[id]==='guess');
 const row=(title,ids)=>ids.length?ch(title+' · '+fa(ids.length),"go('answers','"+e.id+"','all',"+e.ids.indexOf(ids[0])+")"):'';
 return '<section class="card pad routePanel"><div class="row wraps"><h2>درصد وزنی تمرینی</h2><strong class="bigScore">'+percent(value)+'</strong></div>'+
 '<small>میانگین درصدهای خام با ضرایب مدیریت مالی است و رتبه یا تراز رسمی را تخمین نمی‌زند.</small>'+
 (previous?'<p>تغییر نسبت به نوبت قبل همین نوع آزمون · '+percent(gap)+' واحد درصد</p>':'')+
 seedLine(e)+repeatTable(e)+compare+(e.repeats!=null?'<small>'+fa(e.repeats)+' سؤال تکراری در زمان ساخت دفترچه</small>':'')+
 '<div class="sub">کمترین درصد · '+weak.title+' '+percent(weak.p)+' · ضریب '+fa(coef[weak.s])+'</div>'+
 '<div class="flex wraps">'+row('نخستین نزده',e.ids.filter(id=>!e.ans[id]))+row('نخستین نشان',e.ids.filter(id=>e.flags[id]))+
 (needs.length?btn('تحلیل '+fa(needs.length)+' سؤال',"go('answers','"+e.id+"','attention')"):'')+link('برنامهٔ مرور',"go('review')")+(e.seed?ch('تکرار همین دفترچه',`prepareMock('${e.id}')`):'')+'</div></section>'+readinessPanel(e.finished);
}
