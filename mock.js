'use strict';
// Keep whole subject blocks together, including shared passages and charts.
function mockPaper(year){
 const template=yearInfo[year||1405];
 if(!template)throw Error('سال نامعتبر');
 const ids=[],sources=[];
 for(let s=0;s<S.length;s++){
  const eligible=config.years.filter(y=>year?y.year===year:y.layout===template.layout);
  const groups=eligible.map(y=>{
   const rows=Q.filter(q=>q.s===s&&q.y===y.year).sort((a,b)=>a.n-b.n);
   return {year:y.year,rows,seen:rows.filter(q=>u.ans[q.id]).length};
  });
  const fresh=groups.filter(g=>!sources.includes(g.year));
  const pick=shuffle(fresh.length?fresh:groups).sort((a,b)=>a.seen-b.seen)[0];
  sources.push(pick.year);
  if(sources.length===eligible.length)sources.length=0;
  ids.push(...pick.rows.map(q=>q.id));
 }
 return {ids,t:template.minutes,simulation:year?'year':'mix',title:year?'شبیه‌ساز کنکور '+fa(year):'کنکور ترکیبی · الگوی ۱۴۰۵'};
}
function mockPanel(){
 if(u.exam)return '<div class="card pad routePanel">'+btn('ادامهٔ آزمون جاری',"go('test')")+'</div>';
 return '<section class="card pad routePanel mockPanel"><div class="row wraps"><div><small>۸ درس · نمرهٔ منفی یک‌سوم</small><h2>شبیه‌ساز کنکور</h2></div>'+tag('بدون ابزار کمکی')+'</div>'+
 '<div class="mockControls"><label>دفترچه<select id="mockYear" onchange="mockPreview()"><option value="0">ترکیبی با الگوی ۱۴۰۵</option>'+years.map(y=>'<option value="'+y+'">کنکور '+fa(y)+'</option>').join('')+'</select></label>'+
 btn('بررسی دفترچه '+ic('arrow',16),'prepareMock()')+'</div><div id="mockPreview" aria-live="polite">'+mockInfo(0)+'</div></section>';
}
function mockInfo(y){
 return '<b>'+fa(countYear(y||1405))+' سؤال · '+fa(yearInfo[y||1405].minutes)+' دقیقه</b><p class="sub">'+
 (y?'همهٔ سؤال‌های این سال در بانک تراز، به ترتیب شمارهٔ اصلی.':'هر درس یکجا از سال‌های ۱۴۰۲ تا ۱۴۰۵ انتخاب می‌شود. اولویت با سؤال‌های کمتر تمرین‌شده است.')+'</p>';
}
function mockPreview(){$('#mockPreview').innerHTML=mockInfo(+$('#mockYear').value)}
function mockParts(e){
 return S.map((title,s)=>{
  const ids=e.ids.filter(id=>byId[id].s===s);
  return {s,title,ids,i:e.ids.indexOf(ids[0])};
 }).filter(g=>g.ids.length);
}
function prepareMock(){
 if(u.exam)return go('test');
 pending=mockPaper(+$('#mockYear').value);
 const rows=mockParts(pending).map(({title,ids})=>'<li><b>'+title+'</b><span>'+fa(byId[ids[0]].y)+' · '+fa(ids.length)+' سؤال</span></li>').join('');
 pop('<div class="stack"><div class="row"><h2>'+pending.title+'</h2>'+closeBtn+'</div><strong>'+fa(pending.ids.length)+' سؤال در '+fa(pending.t)+' دقیقه</strong><ol class="mockList">'+rows+'</ol>'+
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
 const previous=u.history.find(h=>h.simulation===e.simulation&&h.finished<e.finished&&h.title===e.title);
 const gap=previous?value-mockScore(previous).value:0;
 const needs=e.ids.filter(id=>!e.ans[id]||e.ans[id]!==answer(byId[id])||e.flags[id]||e.confidence[id]==='guess');
 const row=(title,ids)=>ids.length?ch(title+' · '+fa(ids.length),"go('answers','"+e.id+"','all',"+e.ids.indexOf(ids[0])+")"):'';
 return '<section class="card pad routePanel"><div class="row wraps"><h2>درصد وزنی تمرینی</h2><strong class="bigScore">'+percent(value)+'</strong></div>'+
 '<small>میانگین درصدهای خام با ضرایب مدیریت مالی است و رتبه یا تراز رسمی را تخمین نمی‌زند.</small>'+
 (previous?'<p>تغییر نسبت به نوبت قبل همین نوع آزمون · '+percent(gap)+' واحد درصد</p>':'')+
 '<div class="sub">کمترین درصد · '+weak.title+' '+percent(weak.p)+' · ضریب '+fa(coef[weak.s])+'</div>'+
 '<div class="flex wraps">'+row('نخستین نزده',e.ids.filter(id=>!e.ans[id]))+row('نخستین نشان',e.ids.filter(id=>e.flags[id]))+
 (needs.length?btn('تحلیل '+fa(needs.length)+' سؤال',"go('answers','"+e.id+"','attention')"):'')+link('برنامهٔ مرور',"go('review')")+'</div></section>';
}
