// Study text is plain data. Escape it before adding emphasis and directional isolates.
function studyInline(s){
 return esc(s).replace(/\*\*(.+?)\*\*/g,'<strong>$1</strong>').replace(/`([^`]+)`/g,'<bdi dir="ltr">$1</bdi>')
}
function studyParagraph(s){
 const blocks=['']
 for(const sentence of s.split(/(?<=[.؟!])\s+(?=[آ-ی])/u)){
  if(blocks.at(-1).length>135)blocks.push('')
  blocks[blocks.length-1]+=(blocks.at(-1)?' ':'')+sentence
 }
 return blocks.map(t=>'<p>'+studyInline(t)+'</p>').join('')
}
function studyTable(rows){
 let [label,...cols]=rows[0]
 const type=label.match(/^([JTV]):/)?.[1]||'', words=type==='V'
 label=label.replace(/^[JTV]:/,'').trim()
 const cell=(c,n)=>'<td data-col="'+esc(cols[n])+'" dir="auto">'+studyInline(c)+'</td>'
 const row=r=>'<tr>'+r.map(cell).join('')+'</tr>'
 const intro='<div class="row wraps"><strong>'+esc(label)+'</strong>'+
 (words?ch('مرور فعال','wordMode(this)','chip'):'')+'</div>'
 const deck=words?'<div class="wordDeck" hidden>'+rows.slice(1).map(([w,m,x])=>'<details><summary dir="ltr">'+studyInline(w)+'</summary><div dir="auto">'+studyInline(m)+'</div><p dir="ltr">'+studyInline(x)+'</p></details>').join('')+ch('دور تازه با ترتیب دیگر','shuffleWords(this)','chip')+'</div>':''
 return '<section class="studyTable '+(type?'type'+type:'')+(cols.length>3||words?' multi':'')+'">'+intro+deck+
 '<table aria-label="'+esc(label)+'"><thead><tr>'+cols.map(c=>'<th scope="col">'+esc(c)+'</th>').join('')+'</tr></thead><tbody>'+rows.slice(1).map(row).join('')+'</tbody></table></section>'
}
function wordMode(button){
 const box=button.closest('.studyTable'),deck=box.querySelector('.wordDeck')
 deck.hidden=!deck.hidden
 box.querySelector('table').hidden=!deck.hidden
 button.textContent=deck.hidden?'مرور فعال':'نمایش جدول'
}
function shuffleWords(button){
 const deck=button.parentElement
 for(const d of shuffle([...deck.querySelectorAll('details')])){d.open=false;deck.insertBefore(d,button)}
 deck.scrollIntoView({block:'start'})
}
function studyBlocks(lines){
 const result=[]
 for(let n=0;n<lines.length;n++){
  let s=lines[n],type=s[0]
  if(type!=='%'&&type!=='-'){result.push(s);continue}
  const items=[s.slice(1)]
  while(lines[n+1]?.startsWith(type))items.push(lines[++n].slice(1))
  result.push({html:type==='%'?studyTable(items.map(r=>r.split('|'))):'<ul class="studyList">'+items.map(t=>'<li>'+studyInline(t)+'</li>').join('')+'</ul>'})
 }
 return result
}
function repeatedPractice(qs){
 const groups=new Map()
 for(const q of qs){
  const key=q.originalTopic?.trim()
  if(!key)continue
  if(!groups.has(key))groups.set(key,[])
  groups.get(key).push(q)
 }
 const frequent=[...groups].filter(([,g])=>g.length>1).sort((a,b)=>b[1].length-a[1].length)
 if(!frequent.length)return ''
 return '<h4>تمرین تیپ‌های تکراری دفترچه</h4><p>برای هر تیپ یک سؤال باز کن. پاسخ تا زمان انتخاب گزینه یا نمایش حل پنهان است.</p><div class="flex wraps recurring">'+frequent.map(([t,g])=>{
  const q=g.find(x=>!u.ans[x.id])||g[0]
  return ch(esc(t)+' · '+fa(g.length)+' سؤال',"go('practice','"+q.id+"')",'chip')
 }).join('')+'</div>'
}
'use strict';
const artwork=['کرهٔ زمین روی کتاب زبان','کتاب باز در ایوان فیروزه‌ای','حجم‌های هندسی و خط‌کش','ساختار شاخه‌ای سازمان','ترازوی بازار و سکه‌ها','ماشین حساب و سکه','سپر ریسک و نمودار صعودی','دفتر ثبت حساب و مداد','سینی خالی مرور با نشان تأیید','تقویم مطالعه و جوانه','برگهٔ آزمون تکمیل‌شده','جام طلایی رسیدن به هدف'];
function picture(i,cls='stamp'){
 const large=i==='hero';
 return `<img class="${cls}" onload="this.classList.add('artReady')" loading="lazy" decoding="async" src="art/${i}.webp" width="${large?1800:1024}" height="${large?1200:1024}" alt="${large?'کتاب باز در کنار سکه‌ها و نمودار رشد':artwork[i]}">`;
}
function streakDays(){
 const d=new Date();let n=0;
 if(!u.days[today()])d.setDate(d.getDate()-1);
 while(u.days[d.toLocaleDateString('sv-SE')]){n++;d.setDate(d.getDate()-1)}
 return n;
}
function getPlan(days){
 const groups=masteryGroups();
 const weights=config.subjects.map((s,i)=>({...s,weight:s.weight*(u.focus?.includes(i)?1.5:1)}));
 return TarazStudy.studyPlan(groups,weights,days,u.goal);
}
function unitRow(t,label){
 return `<button class="unit" style="--c:${colors[t.s]}" onclick="openTopic('${t.id}')"><span>${t.topic}<small>${t.subject}</small></span><strong>${label}${ic('arrow',16)}</strong></button>`
}
function dashboard(){
 const d=Object.keys(u.days[today()]||{}).length,streak=streakDays(),reviews=Q.filter(isDue).length,flashDue=due().length,last=u.history[0],days=daysLeft();
 const plan=getPlan(1),weak=plan.filter(x=>x.accuracy!==null&&x.accuracy<1).slice(0,3);
 const resume=u.exam?"go('test')":u.resume?`go('practice','${u.resume}')`:u.unit!=null?`go('unit',${u.unit})`:`go('unit',${firstTopic(u.last[0])})`;
 const milestone=d>=u.goal||streak>=7;
 return `<section class="dash"><div class="welcome">${picture('hero','cover')}<div><small>ارشد مدیریت مالی　 /　 کد ضریب ${fa(config.track)}</small>
 <h1>سلام، خوش آمدی</h1><p>${u.exam?'آزمونت هنوز ادامه دارد.':d>=u.goal?'به هدف امروز رسیدی. آفرین!':days>0?fa(days)+' روز تا آزمون، '+fa(u.goal-d)+' فعالیت تا هدف امروز':fa(Q.length)+' سؤال از '+fa(years.at(-1))+' تا '+fa(years[0])+' برای تمرین داری.'}</p>
 ${btn((u.exam?'ادامهٔ آزمون':u.resume||u.unit!=null||u.history.length||Object.keys(u.read).length?'ادامهٔ مطالعه':'شروع مطالعه')+ic('arrow'),resume)}</div></div>
 <div class="card pad stack progressBox"><div class="row"><h2>هدف امروز</h2>${link('تنظیم هدف',"go('planner')")}</div>
 <div class="row"><div class="ring" style="--val:${Math.min(100,d*100/u.goal)}%" title="فعالیت‌های امروز از هدف روزانه"><b><span data-num="${d}">${fa(d)}</span> / ${fa(u.goal)}</b></div>
 <div>${milestone?picture(11,'trophy'):''}<b><span data-num="${streak}">${fa(streak)}</span> روز پیاپی</b><small>زنجیرهٔ مطالعه</small></div></div>
 <div class="row wraps">${link(fa(reviews)+' سؤال مرور',"filterBank(-1,-1,0,'due')")}${link(fa(flashDue)+' فلش‌کارت',flashDue?'flashStart(-1,-1,true)':"go('review')")}</div></div></section>
 <div class="quick">${ch(ic('exam')+' آزمون جدید',"go('exam')") }${ch(ic('review')+' دفتر اشتباهات',"go('review')") }${!u.exam||u.exam.helpers?ch(ic('chart')+' فرمول و محاسبه','openTools()'):''}</div>
 ${coachNav()}
 <section class="dash panels"><div class="card pad"><div class="row wraps"><h2>برنامهٔ امروز</h2>${link('برنامهٔ کامل',"go('planner')")}</div>
 <div id="dailyCard" aria-live="polite">${dailyCard(plan)}</div>
 ${days>0?'<details><summary>سهم تمرین‌های امروز</summary>'+plan.filter(t=>t.suggested).map(t=>unitRow(t,fa(t.suggested)+' تمرین')).join('')+'</details>':link('ساخت برنامه','setup()')}</div>
 <div class="card pad"><h2>نیاز به تمرین بیشتر</h2>${weak.map(t=>unitRow(t,'دقت '+pct(t.accuracy,1))).join('')||`<div class="blankState">${picture(8)}<p>${plan.some(t=>t.n>t.correct)?'داده کافی نیست. برای مقایسهٔ دقت، از هر مبحث دست‌کم ۵ سؤال متفاوت پاسخ بده.':'هنوز پاسخ غلطی در آخرین پاسخ‌ها نیست.'}</p></div>`}
 <hr><div class="row wraps"><b>آخرین آزمون</b>${last?link(esc(last.title)+' · '+percent(score(last.ids.map(id=>byId[id]),last.ans).p),`go('result','${last.id}')`):link('اولین آزمون را بساز',"go('exam')")}</div></div></section>
 <div class="row space"><h2>درس‌های من</h2>${link('همهٔ مباحث',"go('book')")}</div>${subjects()}
 <div class="row space"><h2>دفترچه‌های کنکور</h2>${link('همهٔ سال‌ها',"go('sources')")}</div><div class="grid">${years.slice(0,4).map(y=>ch('کنکور '+fa(y)+tag(fa(countYear(y))+' سؤال'),`filterBank(-1,-1,${y})`,'card lift pad')).join('')}</div>`;
}
const lessonNames=Object.keys(Lessons);
function unit(id){
 if(!/^\d+$/.test(id)||!lessonNames[+id])return book();
 const t=lessonNames[id],a=Lessons[t],qs=Q.filter(q=>q.topic===t),q=qs[0];
 u.last=[q.s,q.b];u.unit=+id;u.resume=null;save();
 if(Object.hasOwn(StudyGuides,q.lessonId))return financeLesson(t,qs,StudyGuides[q.lessonId],StudyBooks[q.s]);
 if(q.s===6 && Object.hasOwn(RiskGuides,t))return financeLesson(t,qs,RiskGuides[t]);
 if(q.s===5 && Object.hasOwn(FinanceGuides,t))return financeLesson(t,qs,FinanceGuides[t]);
 return head(t,S[q.s]+' · '+fa(qs.length)+' سؤال',link('خلاصهٔ فصل و یادداشت‌ها',`go('lesson',${q.s},${q.b})`))+
 `<section class="split" style="--c:${colors[q.s]}"><article class="card pad stack unitBody"><div class="row">${picture(q.s)}${btn('تمرین این مبحث',`openTopic('${q.id}')`)}</div>
 <h2>مفهوم</h2><p>${a.core}</p><h3>قاعدهٔ حل</h3><p>${formatSolution(a.rule)}</p>
 <div class="flat stack"><h3>مثال حل‌شده</h3>${a.example.split(' ← ').map(v=>`<p dir="auto">${v}</p>`).join('')}</div>
 <p class="tip"><b>دام آزمون　</b>${a.trap}</p><h2>خودت را بسنج</h2>
 ${a.cards.map(([front,back],i)=>`<details class="recall"><summary dir="auto">${front}</summary><p dir="auto">${back}</p></details>`).join('')}</article>
 <aside class="card pad stack"><h3>سؤال‌های این مبحث</h3><div class="unitQuestions">${qs.map(z=>ch(fa(z.y)+' · '+fa(z.n),`go('practice','${z.id}')`,'chip')).join('')}</div></aside></section>`;
}
function unitLinks(qs){
 return [...new Set(qs.map(q=>q.lessonId))].map(i=>ch(ic('book',17)+lessonNames[i],`go('unit',${i})`,'ghost soft')).join('');
}
let draft;
function setup(step=1){
 if(step===1)draft={goal:u.goal,target:u.target,focus:u.focus||[]};
 const labels=['تاریخ آزمونت را انتخاب کن','هر روز چند فعالیت انجام می‌دهی؟','روی کدام درس‌ها تمرکز می‌کنی؟'];
 const body=step===1?`<label>تاریخ هدف<input type="date" max="9999-12-31" required min="${today()}" id="when" value="${draft.target}"></label>`:step===2?`<label>تعداد تمرین و مرور روزانه<input type="number" required min="1" max="500" id="daily" value="${draft.goal}"></label>`:
 `<small>درس‌های منتخب یک و نیم برابر وزن می‌گیرند. برای وزن‌های عادی چیزی انتخاب نکن.</small>${order.map(s=>`<label class="focusRow"><input type="checkbox" value="${s}" ${draft.focus.includes(s)?'checked':''}>${S[s]}</label>`).join('')}`;
 pop(`<div class="stack"><div class="row">${tag('گام '+fa(step)+' از ۳')}${link('فعلاً رد شو','dismissIntro()')}</div><h2>${labels[step-1]}</h2>${body}${btn(step===3?'مشاهدهٔ برنامه':'ادامه',`advance(${step})`)}</div>`,'intro');
}
function advance(step){
 if(step===1||step===2){
  const input=$(step===1?'#when':'#daily');if(!input.reportValidity())return;
  if(step===1)draft.target=input.value;else draft.goal=+input.value;
  setup(step+1);return;
 }
 draft.focus=[...modal.querySelectorAll('input:checked')].map(e=>+e.value);
 Object.assign(u,draft);save();dismissIntro();go('planner');
}
function enhance(){
 document.body.dataset.page=page;
 for(const el of document.querySelectorAll('.icon:not([aria-label])'))el.setAttribute('aria-label',el.title||({'＋':'بزرگ‌نمایی','−':'کوچک‌نمایی'}[el.textContent]|| (el.getAttribute('onclick')?.includes('note(')?'یادداشت':'بستن')));
 for(const el of root.querySelectorAll('.bars button')){
  const y=el.getAttribute('onclick').split(',').pop().replace(')','');
  el.title='سال '+fa(y)+'، '+el.firstChild.textContent+' سؤال';el.setAttribute('aria-label',el.title);
 }
 for(const el of root.querySelectorAll('.bar'))el.title=el.parentElement.innerText.split('\n').slice(0,3).join(' · ');
 const motion=matchMedia('(prefers-reduced-motion: reduce), print');
 if(page==='test'||motion.matches)return;
 const ring=root.querySelector('.progressBox .ring');
 if(ring){
  const sweep=parseFloat(ring.style.getPropertyValue('--val'))*3.6;
  ring.style.setProperty('--sweep',sweep+'deg');
  ring.insertAdjacentHTML('afterbegin','<i class="half" aria-hidden="true"></i><i class="half" aria-hidden="true"></i>');
 }
 const start=performance.now();
 for(const el of root.querySelectorAll('[data-num]')){
  const final=el.textContent;
  el.style.minInlineSize=el.getBoundingClientRect().width+'px';
  el.setAttribute('aria-label',final);
  const frame=now=>{
   if(!el.isConnected)return;
   const f=Math.max(0,(now-start)/340);
   if(f>=1||motion.matches){el.textContent=final;return}
   el.textContent=fa(Math.round((1-(1-f)**3)*Number(el.dataset.num)));
   requestAnimationFrame(frame);
  };
  requestAnimationFrame(frame);
 }
}
function dismissIntro(){
 try{localStorage.setItem('taraz-intro-v1','1')}catch{}
 modal.close();
}
function startExperience(){
 window.addEventListener('storage',syncProgress);
 modal.addEventListener('cancel',e=>{if(modal.classList.contains('intro')){e.preventDefault();dismissIntro()}});
 try{
  if(!localStorage.getItem('taraz-intro-v1')){
   if(page==='home'&&!localStorage.getItem(key)&&!u.exam)setup();
  }
 }catch{}
 document.addEventListener('keydown',e=>{
  if(page!=='test'||!u.exam||modal.open||e.altKey||e.metaKey||e.ctrlKey||e.target.matches('input,textarea,select'))return;
  const k=TarazStudy.normalize(e.key);
  if(['1','2','3','4'].includes(k))pick(+k);
  else if(k==='arrowleft')move(idx+1);
  else if(k==='arrowright')move(idx-1);
  else if((k==='f'||k==='ب')&&!e.repeat)mark(pool[idx].id);
  else return;
  e.preventDefault();
 });
 let x,y;
 document.addEventListener('touchstart',e=>{x=e.touches[0].clientX;y=e.touches[0].clientY},{passive:true});
 document.addEventListener('touchend',e=>{
  if(modal.open||!e.target.closest('.flash,.recall'))return;
  const dx=e.changedTouches[0].clientX-x;
  if(Math.abs(dx)<60||Math.abs(e.changedTouches[0].clientY-y)>Math.abs(dx)/2)return;
  const card=e.target.closest('.recall');
  if(card)card.open=!card.open;
  else if(page==='flash'){if(flipped)rate(dx>0?2:0);else{flipped=true;render()}}
 },{passive:true});
}

function financeLesson(t,qs,d,books=null){
 const q=qs[0],titles=['این مبحث چه می‌گوید','مفاهیم اصلی','فرمول‌ها و روابط','مثال حل‌شده','دام‌های کنکوری','جملات کلیدی','خودت را بسنج','برای مطالعهٔ بیشتر'];
 const risk=q.s===6,study=!!books;
 let chartIndex=0;
 const tables=linesOfTables(d[5]);
 function linesOfTables(lines){
  const blocks=[];
  lines.forEach((value,index)=>{
   if(!value.startsWith(':'))return;
   if(!lines[index-1]?.startsWith(':')||value.startsWith('::'))blocks.push([]);
   blocks[blocks.length-1].push(value.replace(/^:+/,'').split('|'));
  });
  return blocks;
 }

 const parts=Array(8).fill(''),[i,title,alt,caption,chapter,lines]=d;
 let k=0,j=0;
 const paragraph=studyParagraph;
 const jump=n=>"document.getElementById('guide"+n+"').scrollIntoView({behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'instant':'smooth'})";
 parts[0]=paragraph('از این مبحث '+fa(qs.length)+' سؤال در بانک '+ (study?S[q.s]:risk?'مدیریت سرمایه‌گذاری و ریسک':'مدیریت مالی')+' دارید.');
 let task=0;
 const sub=s=>esc(s).replaceAll('  •  ','<br>').replaceAll('ᵈ','<sub>d</sub>').replaceAll('ᵖ','<sub>p</sub>').replaceAll('ᵉ','<sub>e</sub>').replaceAll('ᴸ','<sub>L</sub>').replaceAll('ᵁ','<sub>U</sub>');
 for(const line of studyBlocks(lines)){
  if(typeof line!=='string'){parts[k]+=line.html;continue}
  if(line.startsWith('**')){parts[k]+=paragraph(line);continue}
  const bar=line.indexOf('|');
  const a=bar>0?line.slice(1,bar):line.slice(1),b=bar>0?line.slice(bar+1):'';
  switch(line[0]){
   case '§':{
    const [src,fAlt,fCap,fw,fh]=line.slice(1).split('|');
    const isW=src.endsWith('.webp');
    parts[k]+='<figure class="inlineFig"><img loading="lazy" decoding="async" width="'+(fw||(isW?900:600))+'" height="'+(fh||(isW?520:420))+'" src="figures/'+esc(src)+'" alt="'+esc(fAlt)+'"><figcaption>'+esc(fCap)+'</figcaption></figure>';
   }break;
   case '@':parts[k]+='<h4>'+studyInline(line.slice(1))+'</h4>';break;
   case '&':parts[k]+='<div class="relation localMath"><div dir="ltr">'+sub(a)+'</div>'+(b?paragraph(b):'')+'</div>';break;
   case '^':parts[k]+='<details class="tryIt"><summary><strong>تمرین '+fa(++task)+'</strong><span dir="auto">'+studyInline(a)+'</span><small>مشاهدهٔ پاسخ</small></summary>'+paragraph(b)+'</details>';break;
   case '>':parts[k]+='<p class="sample" dir="ltr">'+esc(line.slice(1))+'</p>';break;
   case ':':if(k!==2||line.startsWith('::')){
    const rows=tables[chartIndex++];
    k=2;
    parts[k]+='<div class="relation compareBox"><table><thead><tr>'+rows[0].map(cell=>'<th scope="col">'+esc(cell)+'</th>').join('')+'</tr></thead><tbody>'+rows.slice(1).map(row=>'<tr>'+row.map((cell,n)=>n?'<td dir="auto">'+studyInline(cell)+'</td>':'<th scope="row" dir="auto">'+studyInline(cell)+'</th>').join('')+'</tr>').join('')+'</tbody></table></div>';
   }break;
   case '~':parts[k]+='<div class="relation"><div dir="ltr">'+esc(a)+'<br>'+esc(b)+'</div></div>';break;
   case '#':k=1;parts[k]+='<h3>'+esc(line.slice(1))+'</h3>';break;
   case '=':{const lb=line.lastIndexOf('|');const eq=lb>0?line.slice(1,lb):line.slice(1),ex=lb>0?line.slice(lb+1):'';k=2;parts[k]+='<div class="relation"><div dir="ltr">'+sub(eq)+'</div>'+paragraph(ex)+'</div>';}break;
   case '+':k=3;parts[k]+='<h3>'+fa(++j)+' ・ '+esc(line.slice(1))+'</h3>';break;
   case '!':k=4;parts[k]+='<div class="snare">'+link('آزمون '+fa(byId[a].y)+'، سؤال '+fa(byId[a].n),"go('practice','"+a+"')")+paragraph(b)+'</div>';break;
   case '*':k=5;parts[k]+=paragraph(line.slice(1));break;
   case '?':k=6;parts[k]+=study?'<details class="selfCheck"><summary dir="auto">'+studyInline(a)+'</summary>'+paragraph(b)+'</details>':'<details class="recall"><summary dir="auto">'+studyInline(a)+'</summary><p dir="auto">'+studyInline(b)+'</p></details>';break;
   default:parts[k]+=paragraph(line);
  }
 }
 const figSrc=typeof i==='string'?i:(study?'study-'+i+'.svg':risk?'risk-'+i+'.svg':'finance-'+i+'.webp');
 const isWebp=figSrc.endsWith('.webp');
 const figW=isWebp?(typeof i==='string'?900:1200):600,figH=isWebp?(typeof i==='string'?520:660):420;
 parts[0]+='<figure><img width="'+figW+'" height="'+figH+'" src="figures/'+esc(figSrc)+'" alt="'+esc(alt)+'"><figcaption>'+esc(caption)+'</figcaption></figure>';
 parts[6]+=btn('تمرین '+fa(qs.length)+' سؤال همین مبحث '+ic('arrow'),"openTopic('"+q.id+"')");
 parts[7]=Array.isArray(chapter)
  ?paragraph('برای مطالعهٔ بیشتر، فصل‌های متناظر این مبحث در منابع معرفی‌شده را دنبال کنید (عنوان و شمارهٔ فصل ممکن است در چاپ‌های مختلف تفاوت جزئی داشته باشد):')+'<ul>'+chapter.map(v=>'<li>'+studyInline(v)+'</li>').join('')+'</ul>'
  :paragraph('در منابع زیر، فصل‌های مربوط به «'+chapter+'» را دنبال کنید. عنوان و شمارهٔ فصل ممکن است در چاپ‌های مختلف فرق کند.')+(study?'<ul>'+books.map(v=>'<li>'+esc(v)+'</li>').join('')+'</ul>':risk?'<ul><li>مروری جامع بر مدیریت سرمایه‌گذاری و ریسک، گرجی‌آرا و حسینی</li><li>مدیریت سرمایه‌گذاری، جونز، ترجمهٔ تهرانی</li><li>مبانی مهندسی مالی و مدیریت ریسک، راعی و سعیدی</li><li>مدیریت سرمایه‌گذاری پیشرفته، راعی و پویان‌فر</li></ul>':'<ul><li>مدیریت مالی، رضا تهرانی</li><li>آموزش گام‌به‌گام مدیریت مالی، رضا مناجاتی</li><li>مدیریت مالی نوین، ترجمهٔ جهانخانی و شوری</li></ul>');
 if(study)parts[6]+=repeatedPractice(qs);
 const headings=[];
 parts[1]=parts[1].replace(/<h3>(.*?)<\/h3>/g,(_,name)=>{headings.push(name);return '<h3 id="step'+headings.length+'">'+name+'</h3>'});
 if(headings.length){
  const stepLinks=headings.map((h,n)=>ch(h,jump(1).replace('guide1','step'+(n+1)),'guideLink')).join('');
  parts[1]='<details class="stepList"><summary>انتخاب سرفصل · '+fa(headings.length)+' بخش</summary>'+stepLinks+'</details>'+parts[1];
 }
 const past='<details class="oldDeck"><summary>کارت‌های مرور قبلی</summary>'+Lessons[t].cards.map(([front,back])=>'<details class="recall"><summary>'+esc(front)+'</summary><p>'+esc(back)+'</p></details>').join('')+'</details>';
 const toc=titles.map((v,n)=>ch(fa(n+1)+'  '+v,jump(n),'guideLink')).join('');
 return head(t,S[q.s]+' · جزوهٔ کنکور · '+fa(qs.length)+' سؤال',link('خلاصهٔ فصل و یادداشت‌ها',"go('lesson',"+q.s+","+q.b+")"))+
 '<section class="split '+(study?'studyGuide':'financeGuide')+'"><article class="card pad unitBody"><details class="miniGuide"><summary>فهرست این درسنامه</summary>'+toc+'</details>'+
 parts.map((part,n)=>'<section id="guide'+n+'"><h2><span>'+fa(n+1)+'</span>'+titles[n]+'</h2>'+part+'</section>').join('')+
 (study?past:'')+'</article><aside class="card pad"><div class="guideNav"><h3>مسیر مطالعه</h3>'+toc+'</div><h3>سؤال‌های این مبحث</h3><div class="unitQuestions">'+qs.map(z=>ch(fa(z.y)+' · '+fa(z.n),"go('practice','"+z.id+"')",'chip')).join('')+'</div>'+(study?'':past)+'</aside></section>';
}
