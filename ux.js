'use strict';
const courseHue=['#996123','#157965','#2855aa','#a14c70','#9b580c','#066961','#4557a4','#217280'];
function todayPanel(done,streak,review,cards,days,resume){
 const ratio=Math.min(1,done/u.goal),left=Math.max(0,u.goal-done);
 const ticks=Array.from({length:40},(_,i)=>`<path d="M100 10v${i%5?4:8}" transform="rotate(${i*9} 100 100)" stroke="#90e8d0" opacity="${i%5?.46:.95}"/>`).join('');
 const date=new Intl.DateTimeFormat('fa-IR',{weekday:'long',month:'long',day:'numeric'}).format(new Date());
 const target=u.exam?'آزمونت در جریان است':left?'برنامهٔ امروزت':'هدف امروز کامل شد';
 const action=u.exam?'ادامهٔ آزمون':left?(pathActive()?'ادامهٔ برنامه':'شروع برنامه'):'مرور یکپارچه';
 if(!u.exam)resume=left?'startPath()':"go('review')";
 return `<section class="dash today">
 <div class="dayHero">
 <div><small>${date}</small><h1>${target}</h1>
 <p>${u.exam?'زمان‌سنج هنوز فعال است.':left?fa(left)+' فعالیت تا هدف روزانه':'می‌توانی سراغ مرور بروی.'}</p>
 ${btn(action+ic('arrow',19),resume)}</div>
 <div class="dial" role="img" aria-label="${fa(done)} فعالیت از هدف ${fa(u.goal)}">
 <svg viewBox="0 0 200 200" aria-hidden="true"><g stroke-width="2" stroke-linecap="round">${ticks}</g>
 <circle cx="100" cy="100" r="73" fill="#033e40" stroke="#226b63" stroke-width="10"/>
 <circle cx="100" cy="100" r="73" fill="none" stroke="#67e2bb" stroke-width="10" pathLength="100" stroke-dasharray="${ratio*100} 100" transform="rotate(-90 100 100)"/>
 <circle cx="100" cy="27" r="6" fill="#ffdb86" transform="rotate(${360*ratio} 100 100)"/></svg>
 <div><b>${fa(done)}</b><span>از ${fa(u.goal)} فعالیت</span></div></div></div>
 <div class="card dayStats"><div class="row wraps"><h2>روند مطالعه</h2>${link('تنظیم هدف',"go('planner')")}</div>
 <div class="streak">${ic('target',23)} <strong>${fa(streak)} روز پیاپی</strong><small>${days>0?fa(days)+' روز تا آزمون':''}</small></div>
 <div class="dueLinks">${link('همهٔ مرورها <b>'+fa(dueIDs().length)+'</b>',"go('review')")}${link('فلش‌کارت <b>'+fa(cards)+'</b>',cards?'flashStart(-1,-1,true)':"go('review')")}</div></div></section>`;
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
 <figcaption><strong>از این شکل چه بگیری</strong>${esc(note)}</figcaption></figure>`;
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
