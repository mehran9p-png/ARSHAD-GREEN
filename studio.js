'use strict';
function dayIndex(){return (new Date().getDay()+1)%7}
function baseMinutes(){return u.minutes??Math.min(1440,u.goal*3)}
function budgetMinutes(offset=0){return u.weekMinutes?.[(dayIndex()+offset)%7]??baseMinutes()}
function dailyLimit(){return Math.min(u.goal,Math.floor(budgetMinutes()/3))}
function weekSlots(duration,offset=0){
 return Math.min(u.goal,Math.floor(budgetMinutes(offset)/duration));
}
function horizon(days,duration=3,done=pathDone()){
 if(!(days>0))return 0;
 const full=Math.floor(days/7),tail=days%7;
 let n=0;
 for(let i=0;i<7;i++)n+=weekSlots(duration,i)*(full+Number(i<tail));
 return n-Math.min(done,weekSlots(duration));
}
function weekFields(){
 const labels=['شنبه','یکشنبه','دوشنبه','سه‌شنبه','چهارشنبه','پنجشنبه','جمعه'];
 return `<fieldset class="weekInputs"><legend>تقویم مطالعه</legend><label class="switchWeek"><input type="checkbox" id="useWeek" ${u.weekMinutes?'checked':''} onchange="weekMode()"> زمان جدا برای هر روز هفته</label>
 <div id="scheduleFields" ${u.weekMinutes?'':'hidden'}><small>زمان هر روز را با ساعت و دقیقه وارد کن. صفر یعنی استراحت.</small>
 ${labels.map((title,i)=>{const m=u.weekMinutes?.[i]??baseMinutes();return `<div class="weekInput"><b>${title}</b><label>ساعت<input aria-label="ساعت ${title}" type="number" id="wh${i}" min="0" max="24" value="${Math.floor(m/60)}" required></label><label>دقیقه<input aria-label="دقیقه ${title}" type="number" id="wm${i}" min="0" max="59" value="${m%60}" required></label></div>`}).join('')}</div></fieldset>`;
}
function weekMode(){
 const enabled=$('#useWeek').checked;
 $('#scheduleFields').hidden=!enabled;
 for(const id of ['#hours','#minutes'])$(id).disabled=enabled;
}
function parseWeek(){
 if(!$('#useWeek').checked)return null;
 const times=[];
 for(let i=0;i<7;i++){
  const h=$('#wh'+i),m=$('#wm'+i);
  if(!h.reportValidity()||!m.reportValidity())return false;
  const value=60*+h.value+ +m.value;
  if(value>1440||value>0&&value<3){toast('زمان روز را صفر یا بین ۳ تا ۱۴۴۰ دقیقه بگذار.');m.focus();return false}
  times.push(value);
 }
 return times;
}
function timeFields(){
 const m=baseMinutes();
 return `<label>ساعت در روز<input id="hours" ${u.weekMinutes?"disabled":""} type="number" min="0" max="24" required value="${Math.floor(m/60)}"></label>
 <label>دقیقهٔ اضافه<input id="minutes" ${u.weekMinutes?"disabled":""} type="number" min="0" max="59" required value="${m%60}"></label>
 <label>هدف هفتگی (فعالیت)<input type="number" min="1" max="3500" id="weeklyGoal" required value="${weekGoal()}"></label>`;
}
function capacity(days,minutes,limit,done,demand){
 function space(duration){
  const n=Math.min(limit,Math.floor(minutes/duration));
  return days>0?Math.max(0,n-done)+(days-1)*n:0;
 }
 const short=d=>Math.max(0,demand-space(d));
 return {available:space(3),short:short(3),low:short(2),high:short(4),demand};
}
function workload(){
 const days=daysLeft(),queue=agenda().filter(x=>x.date<u.target);
 const unseen=Q.filter(q=>!u.ans[q.id]),need=new Set([...unseen.map(q=>q.id),...queue.map(x=>x.id)]);
 const reading=[...readings.keys()].filter(id=>!u.readings?.[id]).length;
 const demand=need.size+reading,short=d=>Math.max(0,demand-horizon(days,d));
 return {days,demand,available:horizon(days),short:short(3),low:short(2),high:short(4),reading,unseen:unseen.length,scheduled:need.size-unseen.length};
}
function shortLine(w){
 if(w.days==null)return 'تاریخ آزمون را تعیین کن';
 if(w.days<=0)return w.days===0?'روز آزمون است':'تاریخ آزمون گذشته است';
 return w.short?'کسری برنامه با فرض ۳ دقیقه · '+fa(w.short)+' فعالیت':w.high?'با سرعت کمتر احتمال کسری داری':'ظرفیت برای یک دور تمرین کافی است';
}
function capacityPanel(){
 const w=workload();
 return `<section class="card pad stack capacity"><div class="row wraps"><div><small>ظرفیت تمرین · ${fa(budgetMinutes())} دقیقه امروز</small><h2>${shortLine(w)}</h2></div>${link('تنظیم زمان',"document.querySelector('#target').focus()")}</div>
 ${w.days>0?`<p>تا روز قبل آزمون، ${fa(w.days)} روز و با میانگین ۳ دقیقه، جای ${fa(w.available)} فعالیت داری. کار باقی‌مانده شامل ${fa(w.unseen)} سؤال بی‌پاسخ، ${fa(w.reading)} گام خواندن و ${fa(w.scheduled)} مرور دیگر است.</p>
 <strong>بازهٔ کسری با ۲ تا ۴ دقیقه برای هر فعالیت · ${fa(w.low)} تا ${fa(w.high)}</strong>`:''}
 <small>برای هر فعالیت ۳ دقیقه کنار می‌گذاریم و از سقف تعداد روزانه عبور نمی‌کنیم. این سناریو یک دور بانک، خواندن بخش آغازین هر واحد و مرورهای معلوم را می‌سنجد. زمان خواندن کامل درسنامه، خودآزمایی‌های اضافی و مرورهای تازه می‌توانند کسری را بیشتر کنند.</small></section>`;
}
function weekGoal(){return u.weeklyGoal??Math.max(1,horizon(7,3,0))}
function weekData(offset=0){
 const start=offset*7-(new Date().getDay()+1)%7;
 const days=['شنبه','یکشنبه','دوشنبه','سه‌شنبه','چهارشنبه','پنجشنبه','جمعه'].map((label,i)=>{
  const date=new Date(calendarStart(start+i)),day=date.toLocaleDateString('sv-SE');
  const ids=day<=today()?Object.keys(u.days[day]||{}):[];
  return {label,day,date,ids,n:ids.length};
 });
 const work=days.flatMap(d=>d.ids),qs=work.filter(id=>Object.hasOwn(byId,id));
 return {days,n:work.length,active:days.filter(d=>d.n).length,qs:qs.length,distinct:new Set(qs).size,units:new Set(qs.map(id=>byId[id].lessonId)).size};
}
function weekPanel(offset=0){
 const w=weekData(offset),max=Math.max(1,...w.days.map(d=>d.n));
 return `<section class="card pad weekBox"><div class="row wraps"><h2>${offset?'هفتهٔ پیش':'این هفته'}</h2>${page==='weekly'?tag(fa(w.active)+' روز فعال'):link('گزارش هفته '+ic('arrow',15),"go('weekly')")}</div>
 <div class="weekAmount"><strong>${fa(w.n)}</strong> ${offset?'فعالیت':'از '+fa(weekGoal())+' فعالیت'} ${!offset?'<span class="streak">'+ic('target',15)+fa(streakDays())+' روز پیاپی</span>':''}</div>
 <div class="weeklyBars">${w.days.map(d=>`<div class="${d.day===today()?'now':''}" aria-label="${d.label}، ${d.day>today()?'در پیش':fa(d.n)+' فعالیت'}" title="${d.date.toLocaleDateString('fa-IR')}"><b>${d.day>today()?'–':fa(d.n)}</b><div><i style="height:${100*d.n/max}%"></i></div><small>${d.label.slice(0,1)}</small></div>`).join('')}</div>
 ${page==='weekly'?`<p>${fa(w.qs)} پاسخ روزانه به ${fa(w.distinct)} سؤال متفاوت در ${fa(w.units)} مبحث و ${fa(w.n-w.qs)} فعالیت دیگر.</p>`:''}</section>`;
}
function badge(t){
 if(!t.distinct)return 'شروع نشده';
 if(t.distinct===t.count)return 'پوشش کامل';
 if(t.distinct*2>=t.count)return 'نیمهٔ راه';
 return 'در مسیر';
}
function weekly(){
 const w=weekData(),diff=weekGoal()-w.n,groups=masteryGroups().filter(g=>g.distinct).sort((a,b)=>b.coverage-a.coverage);
 return head('گزارش مطالعه',fa(streakDays())+' روز پیاپی · '+(diff>0?fa(diff)+' فعالیت تا هدف هفته':'به هدف هفته رسیدی'),link('تغییر هدف',"go('planner')"))+
 `<div class="grid two">${weekPanel()}${weekPanel(-1)}</div>
 <p class="sub">شنبه تا جمعه · هر شناسه در یک روز فقط یک بار امتیاز دارد. زنجیره از امروز یا دیروز به عقب شمرده می‌شود. داده‌ها روی همین دستگاه می‌مانند.</p>
 <section class="card pad stack"><div class="row wraps"><h2>نشان‌های پوشش سؤال‌ها</h2>${link('نقشهٔ تسلط',"go('mastery')")}</div>
 <small>از اولین سؤال تا پوشش نیمی و سپس همهٔ سؤال‌های مبحث در کل سوابق. این نشان‌ها درستی پاسخ را اندازه نمی‌گیرند.</small>
 ${groups.map(t=>unitRow(t,badge(t)+' · '+fa(t.distinct)+' از '+fa(t.count))).join('')||btn('اولین تمرین را شروع کن','startPath()')}</section>`;
}
