'use strict';
// References into the frozen guides. Never store a copy of a prompt or its solution.
const prompts=new Map();
lessonNames.forEach((name,unit)=>{
 const course=StudyGuides[unit]||FinanceGuides[name]||RiskGuides[name];
 let index=0;
 for(const line of course[5]){
  if(!['?','^'].includes(line[0]))continue;
  const at=line.indexOf('|'),id='rec'+unit+'-'+index++;
  prompts.set(id,{id,unit,title:name,type:line[0]==='?'?'خودآزمایی':'تمرین درسنامه',front:line.slice(1,at),back:line.slice(at+1)});
 }
});
function pathItem(id){
 if(prompts.has(id))return prompts.get(id);
 if(Object.hasOwn(byId,id)){
  const q=byId[id];return {id,q,title:q.topic,unit:q.lessonId,type:'سؤال کنکور'};
 }
 const card=cards.find(c=>'flash'+c.id===id);
 if(card)return {id,card,title:L[card.s][card.b][0],type:'فلش‌کارت',front:card.title,back:card.body};
}
function pathDue(id){
 if(prompts.has(id))return u.recalls?.[id]?.due;
 if(id.startsWith('flash')){
  const at=u.cards[id.slice(5)]?.date;
  return at?new Date(at).toLocaleDateString('sv-SE'):undefined;
 }
 return u.reviews[id]?.due;
}
function agenda(){
 const keys=[...Object.keys(u.reviews),...Object.keys(u.cards).map(k=>'flash'+k),...Object.keys(u.recalls||{})];
 return keys.map(id=>({id,date:pathDue(id)})).sort((a,b)=>a.date.localeCompare(b.date));
}
function dueIDs(){const day=today();return agenda().filter(x=>x.date<=day).map(x=>x.id)}
function pathDone(){return Object.keys(u.days[today()]||{}).length}
function pathLeft(){return Math.max(0,u.goal-pathDone())}
function pathSignature(){return u.focus.join(',')+'|'+(u.target||'')}
function pathActive(){const a=u.dayPath;return a&&a.day===today()&&a.goal===u.goal&&a.signature===pathSignature()}
function designPath(plan=getPlan(1)){
 const day=today(),log=u.days[day]||{},limit=pathLeft(),items=dueIDs().filter(id=>!log[id]).slice(0,limit);
 if(items.length>=limit)return items;
 const taken=new Set(items);
 const groups=plan.filter(g=>u.deferred?.[g.id]!==day);
 const bins=(groups.length?groups:plan).map(g=>{
  const ids=Q.filter(q=>q.lessonId===g.lesson&&!log[q.id]&&!taken.has(q.id)&&!u.reviews[q.id])
   .sort((a,b)=>Number(!!u.ans[a.id])-Number(!!u.ans[b.id])||b.y-a.y).map(q=>q.id);
  const warm=[...prompts.values()].find(p=>p.unit===g.lesson&&!log[p.id]&&!u.recalls?.[p.id]&&!taken.has(p.id));
  return {g,ids,warm,turn:0};
 });
 // Weighted round robin in short blocks, so one large topic cannot monopolise the day.
 while(items.length<limit){
  const bin=bins.filter(b=>b.ids.length||b.warm).sort((a,b)=>b.g.score/(1+b.turn)-a.g.score/(1+a.turn))[0];
  if(!bin)break;
  if(bin.warm&&(limit-items.length>=3||!bin.ids.length)){items.push(bin.warm.id);bin.warm=null}
  items.push(...bin.ids.splice(0,Math.min(3,limit-items.length)));
  bin.turn++;
 }
 return items;
}
function pathList(plan){
 if(!pathActive())return designPath(plan);
 const log=u.days[today()]||{},day=today();
 return u.dayPath.items.filter(id=>!log[id]&&(!pathDue(id)||pathDue(id)<=day)).slice(0,pathLeft());
}
function startPath(reset=false){
 if(u.exam)return go('test');
 if(reset||!pathActive()){
  u.dayPath={day:today(),goal:u.goal,signature:pathSignature(),items:designPath()};save();
 }
 go('session','daily');
}
function routePanel(plan,expanded=false){
 const ids=pathList(plan),due=dueIDs(),ready=new Set(due);
 const parts=[];
 for(const id of ids){
  const a=pathItem(id),title=ready.has(id)?'مرورهای موعددار':a.title;
  if(parts.at(-1)?.title!==title)parts.push({title,count:0,unit:ready.has(id)?null:a.unit});
  parts.at(-1).count++;
 }
 const show=(list,start=0)=>list.map((g,i)=>'<li><span class="stepNo">'+fa(start+i+1)+'</span><div><b>'+esc(g.title)+'</b><small>'+fa(g.count)+' فعالیت</small></div>'+(g.unit!=null?link('درسنامه',"go(\'unit\',"+g.unit+")"):link('مرور',"go('review')"))+'</li>').join('');
 const num=ids.filter(id=>ready.has(id)).length;
 const cta=ids.length?btn((pathActive()?'ادامهٔ برنامه':'شروع برنامه')+ic('arrow',16),'startPath()'):due.length?btn('مرور باقی‌مانده',"go('session','review')"):ch('مرور آزاد',"go('review')");
 return '<section class="card pad routePanel"><div class="row wraps"><div><small>مسیر امروز · '+fa(pathDone())+' از '+fa(u.goal)+'</small><h2>'+
 (ids.length?fa(num)+' مرور و '+fa(ids.length-num)+' تمرین':pathLeft()?'فعالیت تازه‌ای در صف نیست':'هدف امروز کامل شد')+'</h2></div>'+cta+'</div>'+
 bar(Math.min(pathDone(),u.goal),u.goal)+(parts.length?'<ol class="road">'+show(parts.slice(0,expanded?8:3))+'</ol>':'')+
 (parts.length>(expanded?8:3)?'<details><summary>بقیهٔ برنامه</summary><ol class="road">'+show(parts.slice(expanded?8:3),expanded?8:3)+'</ol></details>':'')+
 (due.length>num?'<small>'+fa(due.length-num)+' مرور دیگر در بخش مرور در دسترس است.</small>':'')+
 (expanded?'<div class="row wraps"><small>مرورهای عقب‌افتاده اول می‌آیند. سپس ضریب، فراوانی، دقت و تمرکز درس‌ها ترتیب تمرین را تعیین می‌کنند. هر فعالیت در روز یک بار حساب می‌شود.</small>'+(pathActive()&&pathLeft()?link('چیدن دوبارهٔ باقی‌مانده','startPath(true)'):'')+'</div>':'')+'</section>';
}
function reviewAgenda(){
 const queue=agenda(),day=today(),due=queue.filter(x=>x.date<=day);
 const counts=Array.from({length:7},(_,i)=>{
  const d=new Date(calendarStart(i)),date=d.toLocaleDateString('sv-SE');
  return {day:i?['ی','د','س','چ','پ','ج','ش'][d.getDay()]:'امروز',label:d.toLocaleDateString('fa-IR',{weekday:'long'}),n:i?queue.filter(x=>x.date===date).length:due.length};
 });
 const peak=Math.max(1,...counts.map(x=>x.n));
 const qs=due.filter(x=>Object.hasOwn(byId,x.id)).length,fc=due.filter(x=>x.id.startsWith('flash')).length;
 const later=queue.find(x=>x.date>day);
 return '<section class="card pad routePanel"><div class="row wraps"><div><small>مرور یکپارچه · از قدیمی‌ترین موعد</small><h2>'+fa(due.length)+' مرور برای امروز</h2></div>'+
 (u.exam?btn('ادامهٔ آزمون',"go('test')"):due.length?btn('شروع مرور یکپارچه',"go('session','review')"):ch('رفتن به درسنامه',"go('book')"))+'</div><div class="sub">'+
 fa(qs)+' سؤال · '+fa(fc)+' فلش‌کارت · '+fa(due.length-qs-fc)+' تمرین و خودآزمایی</div><div class="weekPlot" aria-label="مرورهای هفت روز آینده">'+
 counts.map(x=>'<div title="'+x.label+'" aria-label="'+x.label+' · '+fa(x.n)+' مرور"><b>'+fa(x.n)+'</b><div><i style="height:'+100*x.n/peak+'%"></i></div><small>'+x.day+'</small></div>').join('')+
 '</div><small>'+(later?'موعد بعدی '+new Date(later.date+'T12:00:00').toLocaleDateString('fa-IR')+' · ':'')+
 'ستون امروز شامل مرورهای عقب‌افتاده است. با باز کردن پاسخ تمرین در درسنامه می‌توانی آن را به صف اضافه کنی.</small></section>';
}
function schedulePrompt(id,box){
 if(!prompts.has(id))return;
 if(box.checked)(u.recalls??={})[id]??=TarazStudy.nextReview(today());
 else if(u.recalls)delete u.recalls[id];
 save();box.nextElementSibling.textContent=recallText(id);
}
function recallText(id){
 const due=u.recalls?.[id]?.due;
 return due?'در صف مرور · '+new Date(due+'T12:00:00').toLocaleDateString('fa-IR'):'افزودن به مرور فردا';
}
function recallButton(id){
 return `<label class="memoryTag"><input type="checkbox" ${u.recalls?.[id]?'checked':''} onchange="schedulePrompt('${id}',this)"><span>${recallText(id)}</span></label>`;
}
let activeStep=null;
function session(mode){
 if(u.exam)return head('آزمون در جریان است')+btn('ادامهٔ آزمون',"go('test')");
 const daily=mode==='daily',dest=daily?'planner':'review',title=daily?'برنامهٔ امروز':'مرور یکپارچه';
 if(daily&&!pathActive())return head(title)+btn('شروع برنامهٔ امروز','startPath()');
 const ids=daily?pathList():dueIDs();
 activeStep=null;
 const leave=link('خروج و ذخیره',"go('"+dest+"')");
 if(!ids.length)return '<section class="card pad stack center">'+ic('check',38)+'<h1>'+(daily?(pathLeft()?'پایان این مسیر':'به هدف امروز رسیدی'):'مرورهای موعددار تمام شد')+'</h1><p>'+fa(pathDone())+' فعالیت امروز ثبت شده است.</p><div class="flex wraps">'+(daily&&dueIDs().length?btn('ادامهٔ مرورها',"go('session','review')"):btn('بازگشت به خانه',"go('home')"))+ch('برنامهٔ کامل',"go('planner')")+'</div></section>';
 const a=pathItem(ids[0]);activeStep={...a,daily,day:today()};
 const date=pathDue(a.id);
 const lead=head(title,fa(ids.length)+' فعالیت باقی مانده'+(date?' · موعد '+new Date(date+'T12:00:00').toLocaleDateString('fa-IR'):''),leave);
 const label='<div class="row wraps pathLabel">'+tag(a.type)+'<b>'+esc(a.title)+'</b>'+(a.unit!=null?link('درسنامه',"go('unit',"+a.unit+")"):'')+'</div>';
 if(a.q){
  pool=[a.q];idx=pg=chosen=0;intent='';revealed=false;reviewing=null;
  return lead+label+'<div id="play">'+player()+'</div>';
 }
 return lead+'<article class="card pad stack memory">'+label+'<h2 dir="auto">'+studyInline(a.front)+'</h2><p class="sub">پاسخ را از حافظه بگو و سپس با جواب مقایسه کن.</p>'+
 btn('نمایش پاسخ','revealMemory(this)')+'<div hidden id="memoryBack"><div class="flat">'+studyParagraph(a.back)+'</div><div class="flex wraps">'+ch('نیاز به تکرار · فردا','gradeMemory(false)')+btn('بلدم · '+fa(memoryDelay(a,true))+' روز دیگر','gradeMemory(true)')+'</div></div></article>';
}
function memoryDelay(a,pass){
 const last=a.card?u.cards[a.card.id]?.level:u.recalls?.[a.id]?.stage;
 return [1,5,14,30][pass?Math.min((last??-1)+1,3):0];
}
function revealMemory(el){el.hidden=true;$('#memoryBack').hidden=false;$('#memoryBack button').focus()}
function gradeMemory(pass){
 const a=activeStep;
 if(!a||a.q||page!=='session'||!$('#memoryBack')||$('#memoryBack').hidden)return;
 if(a.day!==today()||pathDue(a.id)>today())return nextStep();
 const days=memoryDelay(a,pass),stage=[1,5,14,30].indexOf(days);
 if(a.card)u.cards[a.card.id]={level:stage,date:calendarStart(days)};
 else (u.recalls??={})[a.id]={stage,due:new Date(calendarStart(days)).toLocaleDateString('sv-SE')};
 earn(a.id,5);save();nextStep();
}
function nextStep(){
 if(page!=='session')return;
 render();window.scrollTo(0,0);root.focus({preventScroll:true});
}
function stepActions(q){
 if(!revealed)return !isDue(q)?'':'<small>اگر میزان اطمینان را مشخص نکنی، پاسخ درستِ مرور برای فردا تکرار می‌شود.</small>';
 const due=pathDue(q.id);
 return '<div class="row wraps stepActions"><small>'+(due?'مرور بعدی · '+new Date(due+'T12:00:00').toLocaleDateString('fa-IR'):'پاسخ ثبت شد')+'</small>'+btn('فعالیت بعدی '+ic('arrow',16),'nextStep()')+'</div>';
}
