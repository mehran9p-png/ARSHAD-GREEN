'use strict';
const courseHue=['#996123','#157965','#2855aa','#a14c70','#9b580c','#066961','#4557a4','#217280'];
function todayPanel(plan,ids){
 const first=pathItem(ids[0]||''),done=pathDone(),cap=dailyLimit(),next=first?.title;
 const date=new Date().toLocaleDateString('fa-IR',{weekday:'long',month:'long',day:'numeric'});
 const title=u.exam?'آزمون در جریان است':next||(!dailyLimit()?'امروز روز استراحت است':!pathLeft()?'هدف امروز کامل شد':'مرورهای امروز تمام شد');
 const cta=u.exam?btn('ادامهٔ آزمون',"go('test')"):next?btn((pathActive()?'ادامهٔ مسیر':'شروع مطالعه')+ic('arrow',18),'startPath()'):btn('مرور آزاد',"go('review')");
 return `<section class="dayHero summit">${vista()}<div class="summitCopy"><div class="stampLine">${date}<span>${ic('target',16)} ${fa(streakDays())} روز پیاپی</span></div>
 <div class="introLine">${first&&!u.exam?(pathDue(first.id)?'مرور امروز':'گام بعدی')+' · '+first.type:'برنامهٔ امروز'}</div><h1>${esc(title)}</h1>
 <div class="trackLine">${bar(Math.min(done,cap),cap)}<strong>${fa(done)} از ${fa(cap)} فعالیت · حدود ${fa(pathLeft()*3)} دقیقه مانده</strong></div>
 <div class="flex wraps">${cta}${link('تنظیم برنامه',"go('planner')")}</div></div></section>`;
}

function jumpTo(id){
 const dest=document.getElementById(id);
 if(!dest)return;
 dest.tabIndex=-1;dest.focus({preventScroll:true});dest.scrollIntoView({block:'start'});
}
function topicFigure(id){
 const [title,note]=diagramNotes[id];
 const src='visual/u'+String(id).padStart(2,'0')+'.svg';
 return `<figure class="uxDiagram" id="topicVisual"><div class="row wraps"><strong>${esc(title)}</strong>${link(ic('zoom',18)+' بزرگ‌نمایی',"zoom('"+src+"',0)")}</div>
 <img width="480" height="268" alt="${esc(title+'، '+note)}" src="${src}" decoding="async">
 <figcaption><strong>از این شکل چه بگیری</strong>${studyInline(note)}</figcaption></figure>`;
}
function diagramLink(id){return '<p class="diagramRef">هنگام مطالعه به شکل '+link('«'+esc(diagramNotes[id][0])+'»',"jumpTo('topicVisual')")+' برگرد.</p>'}
function uxPlayer(){
 const play=$('#play');if(!play)return;
 const current=play.querySelector('.questions .current');current?.setAttribute('aria-current','step');
 play.querySelectorAll('.choices .option').forEach((el,i)=>{
  const state=el.classList.contains('ok')?'، کلید':el.classList.contains('no')?'، پاسخ نادرست':'';
  el.setAttribute('aria-label','گزینهٔ '+fa(i+1)+state);
  if(!el.getAttribute('onclick'))el.setAttribute('aria-disabled','true');
  else el.setAttribute('aria-pressed',String(el.classList.contains('sel')));
 });
 if(page==='bank'&&$('#matchCount'))$('#matchCount').textContent=fa(pool.length)+' سؤال';
 const btn=play.querySelector('.paper');
 if(btn&&!btn.classList.contains('ready'))btn.setAttribute('aria-busy','true');
}
function uxPage(){
 if($('#useWeek'))weekMode();
 $('#nav .on')?.setAttribute('aria-current','page');
 const heading=root.querySelector('h1');
 if(heading)document.title='تراز | '+heading.innerText;
 if(page==='bank')root.querySelector('.heading')?.insertAdjacentHTML('beforeend','<b class="tag" id="matchCount" role="status"></b>');
 root.querySelectorAll('figure:not(.uxDiagram)').forEach(el=>{
  const img=el.querySelector('img'),cap=el.querySelector('figcaption');if(!img||!cap)return;
  const url=img.getAttribute('src');
  if(!/^figures\/[a-zA-Z0-9._-]+$/.test(url))return;
  let opener=document.createElement('button');
  opener.className='expandFig';opener.setAttribute('aria-label','بزرگ‌نمایی '+img.alt);
  opener.onclick=()=>zoom(url,0);img.before(opener);opener.append(img);
  cap.insertAdjacentHTML('afterbegin','<strong>از این شکل چه بگیری</strong>');
 });
 uxPlayer();
}
document.addEventListener('load',ev=>{
 if(ev.target.matches?.('.paper img'))ev.target.parentElement.removeAttribute('aria-busy');
},true);
document.addEventListener('error',ev=>{
 const image=ev.target;
 if(!(image instanceof HTMLImageElement)||!image.isConnected)return;
 const card=image.closest('figure,#paper,.zoom');if(!card||card.querySelector('.retryImage'))return;
 const alert=document.createElement('div');alert.className='retryImage';alert.role='alert';
 alert.textContent='تصویر باز نشد. اتصال را بررسی کن. ';
 const again=document.createElement('button');again.className='link';again.textContent='دریافت دوباره';
 again.onclick=()=>{alert.remove();image.src=image.getAttribute('src')};
 image.parentElement.removeAttribute('aria-busy');alert.append(again);card.append(alert);
},true);
