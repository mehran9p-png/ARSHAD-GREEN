'use strict';
// References into the frozen guides. Never store a copy of a prompt or its solution.
const prompts=new Map(),tips=new Map();
lessonNames.forEach((name,unit)=>{
 const course=StudyGuides[unit]||FinanceGuides[name]||RiskGuides[name];
 let index=0,tip=0;
 for(const line of course[5]){
  if(line.startsWith('*')&&!line.startsWith('**')){
   const id='tip'+unit+'-'+tip++,back=line.slice(1),words=back.split(/\s+/);
   const front='نکتهٔ '+tip.toLocaleString('fa-IR')+' را کامل کن. '+words.slice(0,Math.min(6,Math.floor(words.length/2))).join(' ')+' …';
   tips.set(id,{id,unit,title:name,type:'جملهٔ کلیدی',front,back});
  }
  if(!['?','^'].includes(line[0]))continue;
  const at=line.replace(/`[^`]+`/g,v=>' '.repeat(v.length)).indexOf('|'),id='rec'+unit+'-'+index++;
  prompts.set(id,{id,unit,title:name,type:line[0]==='?'?'خودآزمایی':'تمرین درسنامه',front:line.slice(1,at),back:line.slice(at+1)});
 }
});
const readings=new Map();
lessonNames.forEach((title,unit)=>{
 const guide=StudyGuides[unit]||FinanceGuides[title]||RiskGuides[title];
 const lines=[];
 for(const line of guide[5]){
  if(lines.length&&/^[#=+!?^*]/.test(line))break;
  if(/^[آ-یA-Za-z۰-۹0-9«(]/.test(line)||line.startsWith('- '))lines.push(line);
  if(lines.join(' ').split(/\s+/).length>=155)break;
 }
 const id='read'+unit+'-0';
 readings.set(id,{id,unit,title,lines,reading:true,type:'خواندن بخش آغازین'});
});
function enrollTips(unit){
 for(const t of tips.values())if(unit===undefined||t.unit===unit)(u.recalls??={})[t.id]??=TarazStudy.nextReview(today());
}
function addAllTips(){enrollTips();save();render();toast('جمله‌های کلیدی تازه برای فردا ثبت شدند.')}
function completeReading(){
 const a=activeStep;
 if(page!=='session'||!a?.reading||a.day!==today())return;
 (u.readings??={})[a.id]=today();
 enrollTips(a.unit);earn(a.id,5);save();nextStep();
}
function readStep(a){
 return `<article class="card pad readingBlock"><h2>${esc(a.title)}</h2>${a.lines.map(studyParagraph).join('')}
 <h3>جمله‌های کلیدی</h3>${[...tips.values()].filter(t=>t.unit===a.unit).map(t=>studyParagraph(t.back)).join('')}
 <small>با ثبت مطالعه، نکته‌های تازهٔ این مبحث برای مرور فردا به صف اضافه می‌شوند. این گام فقط شروع مبحث است.</small><div class="flex wraps">${btn('خواندم و ادامه می‌دهم','completeReading()')}${link('درسنامهٔ کامل',`go('unit',${a.unit})`)}</div></article>`;
}
function pathItem(id){
 if(readings.has(id))return readings.get(id);
 if(tips.has(id))return tips.get(id);
 if(prompts.has(id))return prompts.get(id);
 if(Object.hasOwn(byId,id)){
  const q=byId[id];return {id,q,title:q.topic,unit:q.lessonId,type:'سؤال کنکور'};
 }
 const card=cards.find(c=>'flash'+c.id===id);
 if(card)return {id,card,title:L[card.s][card.b][0],type:'فلش‌کارت',front:card.title,back:card.body};
}
function pathDue(id){
 if(prompts.has(id)||tips.has(id))return u.recalls?.[id]?.due;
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
function pathLeft(){return Math.max(0,dailyLimit()-pathDone())}
function pathSignature(){return u.focus.join(',')+'|'+(u.target||'')+(u.minutes?'|'+u.minutes:'')+(u.weekMinutes?'|'+u.weekMinutes.join(','):'')}
function pathActive(){const a=u.dayPath;return a&&a.day===today()&&a.goal===u.goal&&a.signature===pathSignature()}
function designPath(plan=getPlan(1)){
 const day=today(),log=u.days[day]||{},limit=pathLeft(),items=dueIDs().filter(id=>!log[id]).slice(0,limit);
 if(items.length>=limit)return items;
 const taken=new Set(items);
 const w=workload();
 // Spend only spare capacity on extra recall drills as the exam approaches.
 let spare=w.days>0?Math.max(0,w.available-w.demand):limit;
 const groups=plan.filter(g=>u.deferred?.[g.id]!==day);
 const ranked=groups.length?groups:plan;
 const book=ranked.map(g=>'read'+g.lesson+'-0').find(id=>!u.readings?.[id]&&!log[id]);
 if(book&&limit-items.length>=2&&(limit>=5||u.weekMinutes||!w.unseen))items.push(book);
 const bins=ranked.map(g=>{
  const ids=Q.filter(q=>q.lessonId===g.lesson&&!log[q.id]&&!taken.has(q.id)&&!u.reviews[q.id])
   .sort((a,b)=>Number(!!u.ans[a.id])-Number(!!u.ans[b.id])||b.y-a.y).map(q=>q.id);
  const warm=[...prompts.values()].find(p=>p.unit===g.lesson&&!log[p.id]&&!u.recalls?.[p.id]&&!taken.has(p.id));
  return {g,ids,warm,turn:0};
 });
 // Weighted round robin in short blocks, so one large topic cannot monopolise the day.
 while(items.length<limit){
  const fresh=bins.some(b=>b.ids.length&&!u.ans[b.ids[0]]);
  const bin=bins.filter(b=>fresh?b.ids.length&&!u.ans[b.ids[0]]:b.ids.length||b.warm).sort((a,b)=>b.g.score/(1+b.turn)-a.g.score/(1+a.turn))[0];
  if(!bin)break;
  if(bin.warm&&(!bin.ids.length||spare>0&&limit-items.length>=3)){
   items.push(bin.warm.id);bin.warm=null;spare--;
  }
  items.push(...bin.ids.splice(0,Math.min(3,limit-items.length,fresh?bin.ids.filter(id=>!u.ans[id]).length:3)));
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
  const a=pathItem(id),title=ready.has(id)?'مرورهای موعددار':(a.reading?'خواندن · ':a.q?'تست · ':'خودآزمایی · ')+a.title;
  const t=plan.find(t=>t.lesson===a.unit);
  const reason=ready.has(id)?'رسیدن موعد و جلوگیری از فراموشی':a.reading?'آشنایی با مبحث و انتقال نکته‌ها به مرور':t?(t.accuracy==null?'تکمیل نمونهٔ پاسخ‌ها':'دقت '+precision(t))+' · ضریب '+fa(coef[t.s])+' · '+fa(t.count)+' سؤال بانک':'تمرین بازیابی';
  if(parts.at(-1)?.title!==title)parts.push({title,reason,count:0,unit:ready.has(id)?null:a.unit});
  parts.at(-1).count++;
 }
 const show=(list,start=0)=>list.map((g,i)=>'<li><span class="stepNo">'+fa(start+i+1)+'</span><div><b>'+esc(g.title)+'</b><small>'+fa(g.count)+' فعالیت · حدود '+fa(g.count*3)+' دقیقه</small><small>'+g.reason+'</small></div>'+(g.unit!=null?link('درسنامه',"go(\'unit\',"+g.unit+")"):link('مرور',"go('review')"))+'</li>').join('');
 const num=ids.filter(id=>ready.has(id)).length;
 const cta=ids.length?btn((pathActive()?'ادامهٔ برنامه':'شروع برنامه')+ic('arrow',16),'startPath()'):due.length?btn('مرور باقی‌مانده',"go('session','review')"):ch('مرور آزاد',"go('review')");
 return '<section class="card pad routePanel"><div class="row wraps"><div><small>مسیر امروز · '+fa(pathDone())+' از '+fa(dailyLimit())+'</small><h2>'+
 (ids.length?fa(ids.length*3)+' دقیقه · '+fa(num)+' مرور و '+fa(ids.length-num)+' فعالیت دیگر':pathLeft()?'فعالیت تازه‌ای در صف نیست':dailyLimit()?'هدف امروز کامل شد':'روز استراحت')+'</h2></div>'+cta+'</div>'+
 bar(Math.min(pathDone(),dailyLimit()),dailyLimit())+(parts.length?'<ol class="road">'+show(parts.slice(0,expanded?8:3))+'</ol>':'')+
 (parts.length>(expanded?8:3)?'<details><summary>بقیهٔ برنامه</summary><ol class="road">'+show(parts.slice(expanded?8:3),expanded?8:3)+'</ol></details>':'')+
 (due.length>num?'<small>'+fa(due.length-num)+' مرور خارج از ظرفیت این مسیر است و در صف می‌ماند.</small>':'')+
 (expanded?'<div class="row wraps"><small>مرورهای موعددار اول می‌آیند. وقتی تا آزمون ظرفیت اضافه نداری، سؤال‌های بی‌پاسخ پیش از خودآزمایی تازه قرار می‌گیرند. سپس ضریب، فراوانی، دقت و تمرکز درس‌ها ترتیب تمرین را تعیین می‌کنند. هر فعالیت در روز یک بار حساب می‌شود.</small>'+(pathActive()&&pathLeft()?link('چیدن دوبارهٔ باقی‌مانده','startPath(true)'):'')+'</div>':'')+'</section>';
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
 return '<section class="card pad routePanel"><div class="row wraps"><div><small>مرور یکپارچه · از قدیمی‌ترین موعد</small><h2>'+fa(due.length)+' مرور برای امروز</h2>'+overflowHint(due.length)+'</div>'+
 (u.exam?btn('ادامهٔ آزمون',"go('test')"):due.length?btn('شروع مرور یکپارچه',"go('session','review')"):ch('رفتن به درسنامه',"go('book')"))+'</div><div class="sub">'+
 fa(qs)+' سؤال · '+fa(fc)+' فلش‌کارت · '+fa(due.length-qs-fc)+' تمرین، نکته و خودآزمایی</div><div class="weekPlot" aria-label="مرورهای هفت روز آینده">'+
 counts.map(x=>'<div title="'+x.label+'" aria-label="'+x.label+' · '+fa(x.n)+' مرور"><b>'+fa(x.n)+'</b><div><i style="height:'+100*x.n/peak+'%"></i></div><small>'+x.day+'</small></div>').join('')+
 '</div><small>'+(later?'موعد بعدی '+new Date(later.date+'T12:00:00').toLocaleDateString('fa-IR')+' · ':'')+
 'ستون امروز شامل مرورهای عقب‌افتاده است. با باز کردن پاسخ تمرین یا انتخاب جملهٔ کلیدی در درسنامه می‌توانی آن را به صف اضافه کنی.</small>'+ch('افزودن همهٔ نکته‌های کلیدی به صف فردا','addAllTips()')+'</section>';
}
function schedulePrompt(id,box){
 if(!prompts.has(id)&&!tips.has(id))return;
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
 const a=pathItem(ids[0]);activeStep={...a,daily,day:today(),prior:u.reviews[a.id]};
 const date=pathDue(a.id);
 const lead=head(title,fa(ids.length)+' فعالیت باقی مانده'+(date?' · موعد '+new Date(date+'T12:00:00').toLocaleDateString('fa-IR'):''),leave);
 const label='<div class="row wraps pathLabel">'+tag(a.type)+'<b>'+esc(a.title)+'</b>'+(a.unit!=null?link('درسنامه',"go('unit',"+a.unit+")"):'')+'</div>';
 if(a.reading)return lead+label+readStep(a);
 if(a.q){
  pool=[a.q];idx=pg=chosen=0;intent='';revealed=false;reviewing=null;
  return lead+label+'<div id="play">'+player()+'</div>';
 }
 return lead+'<article class="card pad stack memory">'+label+'<h2 dir="auto">'+studyInline(a.front)+'</h2><p class="sub">پاسخ را از حافظه بگو و سپس با جواب مقایسه کن.</p>'+
 btn('نمایش پاسخ','revealMemory(this)')+'<div hidden id="memoryBack"><div class="flat">'+studyParagraph(a.back)+'</div><div class="flex wraps">'+ratingButtons(a)+'</div></div></article>';
}
function memoryDelay(a,pass){
 return adaptiveReview(memorySource(a),pass?3:1).fsrs.interval;
}
function revealMemory(el){el.hidden=true;$('#memoryBack').hidden=false;$('#memoryBack button').focus()}
function gradeMemory(rating){
 const a=activeStep;
 if(!a||a.q||page!=='session'||!$('#memoryBack')||$('#memoryBack').hidden)return;
 if(a.day!==today()||pathDue(a.id)>today())return nextStep();
 const old=memorySource(a);
 if(a.card)u.cards[a.card.id]=flashRecord(old,rating);
 else (u.recalls??={})[a.id]=adaptiveReview(old,rating);
 earn(a.id,5);save();nextStep();
}
function nextStep(){
 if(page!=='session')return;
 render();window.scrollTo(0,0);root.focus({preventScroll:true});
}
function stepActions(q){
 if(!revealed)return !isDue(q)?'':'<small>اگر میزان اطمینان را مشخص نکنی، پاسخ درستِ مرور برای فردا تکرار می‌شود.</small>';
 const due=pathDue(q.id);
 return (activeStep?.prior||due?ratingButtons(activeStep):'')+'<div class="row wraps stepActions"><small>'+(due?'مرور بعدی · '+new Date(due+'T12:00:00').toLocaleDateString('fa-IR'):'پاسخ ثبت شد')+'</small>'+btn('فعالیت بعدی '+ic('arrow',16),'nextStep()')+'</div>';
}
function overflowHint(n){
 const spill=Math.max(0,n-pathLeft());
 return '<small>ظرفیت باقی‌ماندهٔ امروز '+fa(pathLeft())+' فعالیت · سرریز '+fa(spill)+' مرور'+(spill?'، بدون حذف یا تغییر موعد':'')+'</small>';
}
function memorySource(a){return a.q?a.prior:a.card?u.cards[a.card.id]:u.recalls?.[a.id]}
function ratingButtons(a){
 const old=memorySource(a);
 return `<div class="ratings"><small>چقدر به یاد داشتی؟ فاصلهٔ پیشنهادی FSRS</small><div class="ratingGrid">${['دوباره','سخت','خوب','آسان'].map((label,i)=>{
  const t=adaptiveReview(old,i+1);
  return ch(label+'<small>'+fa(t.fsrs.interval)+' روز</small>',(a.q?'rateQuestion':'gradeMemory')+'('+(i+1)+')',i===2?'btn':'ghost');
 }).join('')}</div></div>`;
}
function rateQuestion(grade){
 const a=activeStep;
 if(!a?.q||page!=='session'||!revealed||a.id!==pool[idx]?.id||a.day!==today())return;
 u.reviews[a.id]=adaptiveReview(a.prior,grade);
 save();nextStep();
}
