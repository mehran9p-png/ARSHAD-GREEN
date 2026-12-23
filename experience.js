// Study text is plain data. Escape it before adding emphasis and directional isolates.
function studyInline(s){
 s=cleanText(s);
 return TarazMath.inline(s)
}
function studyParagraph(s){
 s=cleanText(s);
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
 const cell=(c,n)=>'<td data-col="'+esc(cols[n])+'" dir="auto"><span aria-hidden="true" class="mobileLabel">'+studyInline(cols[n]||'')+'</span>'+studyInline(c)+'</td>'
 const row=r=>'<tr>'+r.map(cell).join('')+'</tr>'
 const intro='<div class="row wraps"><strong>'+studyInline(label)+'</strong>'+
 (words?ch('مرور فعال','wordMode(this)','chip'):'')+'</div>'
 const deck=words?'<div class="wordDeck" hidden>'+rows.slice(1).map(([w,m,x])=>'<details><summary dir="ltr">'+studyInline(w)+'</summary><div dir="auto">'+studyInline(m)+'</div><p dir="ltr">'+studyInline(x)+'</p></details>').join('')+ch('دور تازه با ترتیب دیگر','shuffleWords(this)','chip')+'</div>':''
 return '<section class="studyTable '+(type?'type'+type:'')+(cols.length>3||words||rows.some(row=>row.some(v=>/[=^_√∑Σ∫]/.test(v)))?' multi':'')+'">'+intro+deck+
 '<table aria-label="'+esc(label)+'"><thead><tr>'+cols.map(c=>'<th scope="col">'+studyInline(c)+'</th>').join('')+'</tr></thead><tbody>'+rows.slice(1).map(row).join('')+'</tbody></table></section>'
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
 if(!Object.keys(u.days[today()]||{}).length)d.setDate(d.getDate()-1);
 while(Object.keys(u.days[d.toLocaleDateString('sv-SE')]||{}).length){n++;d.setDate(d.getDate()-1)}
 return n;
}
function getPlan(days){
 const groups=masteryGroups();
 const weights=config.subjects.map((s,i)=>({...s,weight:s.weight*(u.focus?.includes(i)?1.5:1)}));
 const slots=typeof horizon==='function'?horizon(days,3,days===daysLeft()?pathDone():0):null;
 if(slots!==null&&(u.weekMinutes||slots===0)){
  const plan=TarazStudy.studyPlan(groups,weights,1,Math.max(1,slots));
  if(!slots)plan.forEach(t=>t.suggested=0);
  return plan;
 }
 return TarazStudy.studyPlan(groups,weights,days,typeof dailyLimit==="function"?dailyLimit():u.goal);
}
function unitRow(t,label){
 return `<button class="unit" style="--c:${colors[t.s]}" onclick="openTopic('${t.id}')"><span>${t.topic}<small>${t.subject}</small></span><strong>${label}${ic('arrow',16)}</strong></button>`
}
function dashboard(){
 const plan=getPlan(1),ids=pathList(plan),w=workload(),due=dueIDs();
 const weak=plan.filter(t=>t.accuracy!=null&&t.accuracy<1).sort((a,b)=>a.accuracy-b.accuracy).slice(0,3);
 const resume=u.resume?`go('practice','${u.resume}')`:`go('unit',${u.unit??firstTopic(u.last[0])})`;
 const date=new Date().toLocaleDateString('fa-IR',{weekday:'long',month:'long',day:'numeric'});
 return `<div class="deskTitle"><h1>برنامهٔ امروز</h1><span>${ic('calendar',18)}${date}</span>
 ${ch(ic('target',17)+' تنظیم برنامه',"go('planner')")}</div>
 ${todayPanel(plan,ids)}
 <div class="launches">
 ${[
 ['book','آخرین مطالعه',u.resume?'ادامهٔ تمرین از آخرین سؤال':'بازگشت به آخرین مبحث',resume],
 ['exam','شبیه‌ساز کنکور','آزمون سالانه و سفارشی',"go('exam')"],
 ['review','مرور امروز',fa(due.length)+' مورد برای مرور',"go('review')"],
 ...(!u.exam||u.exam.helpers?[['formulas','فرمول و محاسبه','ابزارهای مالی و ماشین‌حساب','openTools()']]:[])
 ].map(([icon,title,sub,action])=>`<button class="launch" onclick="${action}"><span>${ic(icon,23)}</span><div><b>${title}</b><small>${sub}</small></div>${ic('arrow',18)}</button>`).join('')}
 </div>
 <div class="dashGrid"><div class="mainTrack">${routePanel(plan)}</div>
 <div class="sideTrack">${weekPanel()}
 <button class="formulaDoor card" onclick="go('formulas')"><span>${ic('formulas',26)}</span><div><b>مرور فرمول‌ها</b><small>جست‌وجو در روابط درس‌ها</small></div>${ic('arrow')}</button></div></div>
 <div class="metrics">${[['review',fa(due.length)+' مرور','موعد امروز و قبل','review'],['book',fa(pathLeft())+' فعالیت','تا هدف امروز','planner'],['exam',w.days>0?fa(w.days)+' روز':'تاریخ آزمون',w.days>0?'تا کنکور':'تنظیم برنامه','planner']].map(([icon,a,b,k])=>`<button onclick="go('${k}')"><span>${ic(icon,22)}</span><div><strong>${a}</strong><small>${b}</small></div></button>`).join('')}</div>
 ${w.days>0&&w.high?`<div class="caution">${shortLine(w)} · بازهٔ کسری ${fa(w.low)} تا ${fa(w.high)} فعالیت با فرض ۲ تا ۴ دقیقه ${link('جزئیات ظرفیت',"go('planner')")}</div>`:''}
 <div class="lower">
 <section class="card pad stack weakBox"><div class="row wraps"><h2>کجا بیشتر تمرین کنم؟</h2>${link('نقشهٔ تسلط',"go('mastery')")}</div>
 ${weak.map(t=>unitRow(t,precision(t)+' · '+fa(t.distinct)+' سؤال')).join('')||`<p>${plan.some(t=>t.accuracy!==null)?'در مباحث با دادهٔ کافی، خطایی ثبت نشده است.':'برای تشخیص نقطهٔ ضعف دادهٔ کافی نیست. از هر مبحث به ۵ سؤال متفاوت پاسخ بده.'}</p>`}
 ${weak.length?'<small>کمترین دقت در همهٔ تلاش‌ها، پس از پاسخ به ۵ سؤال متفاوت در هر مبحث</small>':''}
 ${ch(ic('note')+' دفتر اشتباهات',"go('mistakes')")}</section></div>

 <div class="row space"><h2>درس‌های من</h2>${link('همهٔ مباحث',"go('book')")}</div>${subjects()}
 <div id="dailyCard" aria-live="polite">${dailyCard(plan)}</div>
 <div class="row space"><h2>دفترچه‌های کنکور</h2>${link('همهٔ سال‌ها',"go('sources')")}</div><div class="grid">${years.slice(0,4).map(y=>ch('کنکور '+fa(y)+tag(fa(countYear(y))+' سؤال'),`filterBank(-1,-1,${y})`,'card lift pad')).join('')}</div>`;
}
const lessonNames=Object.keys(Lessons);
function unit(id){
 if(!/^\d+$/.test(id)||!lessonNames[+id])return book();
 const t=lessonNames[+id],a=Lessons[t],qs=Q.filter(q=>q.topic===t),q=qs[0];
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
 const labels=['تاریخ آزمونت را انتخاب کن','هر روز چقدر فرصت داری؟','روی کدام درس‌ها تمرکز می‌کنی؟'];
 const body=step===1?`<label>تاریخ هدف<input type="date" max="9999-12-31" required min="${today()}" id="when" value="${draft.target}"></label>`:step===2?`<label>سقف فعالیت روزانه<input type="number" required min="1" max="500" id="daily" value="${draft.goal}"></label><label>زمان تمرین روزانه به دقیقه<input type="number" required id="duration" value="${budgetMinutes()}" min="3" max="1440"></label><small>هر فعالیت را ۳ دقیقه در نظر می‌گیریم. برنامه از ظرفیت زمان یا سقف تعداد فراتر نمی‌رود.</small>`:
 `<small>درس‌های منتخب یک و نیم برابر وزن می‌گیرند. برای وزن‌های عادی چیزی انتخاب نکن.</small>${order.map(s=>`<label class="focusRow"><input type="checkbox" value="${s}" ${draft.focus.includes(s)?'checked':''}>${S[s]}</label>`).join('')}`;
 pop(`<div class="stack"><div class="setupBrand">${ic('book',26)} برنامه‌ریزی مطالعه در تراز</div><div class="row">${tag('گام '+fa(step)+' از ۳')}${link('فعلاً رد شو','dismissIntro()')}</div><progress class="setupSteps" aria-label="پیشرفت راه‌اندازی" max="3" value="${step}"></progress><h2>${labels[step-1]}</h2>${body}${btn(step===3?'مشاهدهٔ برنامه':'ادامه',`advance(${step})`)}</div>`,'intro');
}
function advance(step){
 if(step===1||step===2){
  const input=$(step===1?'#when':'#daily');if(!input.reportValidity())return;
  if(step===1)draft.target=input.value;else {if(!$('#duration').reportValidity())return;draft.goal=+input.value;draft.minutes=+$('#duration').value;}
  setup(step+1);return;
 }
 draft.focus=[...modal.querySelectorAll('input:checked')].map(e=>+e.value);
 Object.assign(u,draft);save();dismissIntro();go('planner');
}
function enhance(){
 document.body.dataset.page=page;uxPage();
 for(const el of document.querySelectorAll('.icon:not([aria-label])'))el.setAttribute('aria-label',el.title||({'＋':'بزرگ‌نمایی','−':'کوچک‌نمایی'}[el.textContent]|| (el.getAttribute('onclick')?.includes('note(')?'یادداشت':'بستن')));
 for(const el of root.querySelectorAll('.bars button')){
  const y=el.getAttribute('onclick').split(',').pop().replace(')','');
  el.title='سال '+fa(y)+'، '+el.firstChild.textContent+' سؤال';el.setAttribute('aria-label',el.title);
 }
 for(const el of root.querySelectorAll('.bar'))el.title=el.parentElement.innerText.split('\n').slice(0,3).join(' · ');
 const motion=matchMedia('(prefers-reduced-motion: reduce), print');
 if(u.exam||page==='test'||motion.matches)return;
 const ring=root.querySelector('.progressBox .ring');
 if(ring){
  const sweep=parseFloat(ring.style.getPropertyValue('--val'))*3.6;
  ring.style.setProperty('--sweep',sweep+'deg');
  ring.insertAdjacentHTML('afterbegin','<i class="half" aria-hidden="true"></i><i class="half" aria-hidden="true"></i>');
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
 const jump=n=>"jumpTo('guide"+n+"')";
 parts[0]=paragraph('از این مبحث '+fa(qs.length)+' سؤال در بانک '+ (study?S[q.s]:risk?'مدیریت سرمایه‌گذاری و ریسک':'مدیریت مالی')+' دارید.');
 let task=0,tipIndex=0,recIndex=0;
 const sub=s=>TarazMath.prose(s,true);
 const blocks=studyBlocks(lines);
 let passage=false,readingNo=0;
 const opening=openingText(q.lessonId,t,lines);
 parts[0]+=opening;
 parts[1]+=extension(q.lessonId);
 for(const [pos,line] of blocks.entries()){
  if(typeof line!=='string'){parts[k]+=line.html;continue}
  if(q.lessonId===46&&line.startsWith('#'))passage=/^#(?:۴ |۵٫۵ )/.test(line);
  if(passage)k=6;
  if(line.startsWith('*(Paragraph')){
   parts[6]+='<p lang="en" dir="ltr" class="passage">'+studyInline(line.replace(/^\*\((Paragraph \d+)\)\*/, '$1.'))+'</p>';
   if(q.lessonId===46)parts[5]+=studyParagraph(teaching.passage[readingNo++][1])+recallButton('tip46-'+tipIndex++);
   continue;
  }
  if(line.startsWith('**')){parts[k]+=paragraph(line);continue}
  const bar=line.replace(/`[^`]+`/g,part=>' '.repeat(part.length)).indexOf('|');
  const a=bar>0?line.slice(1,bar):line.slice(1),b=bar>0?line.slice(bar+1):'';
  switch(line[0]){
   case '§':{
    const [src,fAlt,fCap,fw,fh]=line.slice(1).split('|');
    const isW=src.endsWith('.webp');
    parts[k]+='<figure class="inlineFig"><img loading="lazy" decoding="async" width="'+(fw||(isW?900:600))+'" height="'+(fh||(isW?520:420))+'" src="figures/'+esc(src)+'" alt="'+esc(fAlt.replaceAll('*',''))+'"><figcaption>'+studyInline(fCap)+'</figcaption>'+figureMath(src)+'</figure>';
   }break;
   case '@':parts[typeof blocks[pos+1]==='string'&&blocks[pos+1].startsWith('^')?6:k]+='<h4>'+studyInline(line.slice(1))+'</h4>';break;
   case '&':parts[k]+='<div class="relation localMath"><div dir="ltr">'+sub(a)+'</div>'+(b?paragraph(b):'')+'</div>';break;
   case '^':parts[6]+='<details class="tryIt"><summary><strong>تمرین '+fa(++task)+'</strong><span dir="auto">'+studyInline(a)+'</span><small>مشاهدهٔ پاسخ</small></summary>'+paragraph(b)+recallButton('rec'+q.lessonId+'-'+recIndex++)+'</details>';break;
   case '>':parts[k]+='<p class="sample" dir="ltr">'+studyInline(line.slice(1))+'</p>';break;
   case ':':if(k!==2||line.startsWith('::')){
    const rows=tables[chartIndex++];
    k=2;
    parts[k]+='<div class="relation compareBox"><table><thead><tr>'+rows[0].map(cell=>'<th scope="col">'+studyInline(cell)+'</th>').join('')+'</tr></thead><tbody>'+rows.slice(1).map(row=>'<tr>'+row.map((cell,n)=>n?'<td dir="auto">'+studyInline(cell)+'</td>':'<th scope="row" dir="auto">'+studyInline(cell)+'</th>').join('')+'</tr>').join('')+'</tbody></table></div>';
   }break;
   case '~':parts[k]+='<div class="relation"><div dir="ltr">'+esc(a)+'<br>'+esc(b)+'</div></div>';break;
   case '#':k=passage?6:1;parts[k]+='<h3>'+studyInline(line.slice(1))+'</h3>';break;
   case '=':{k=2;parts[k]+=relationCard(splitRelation(line));}break;
   case '+':k=3;parts[k]+='<h3>'+fa(++j)+' ・ '+studyInline(a)+'</h3>'+(b?paragraph(b):'');break;
   case '!':k=4;parts[k]+='<div class="snare">'+link('آزمون '+fa(byId[a].y)+'، سؤال '+fa(byId[a].n),"go('practice','"+a+"')")+paragraph(b)+'</div>';break;
   case '*':k=5;parts[k]+=paragraph(line.slice(1))+recallButton('tip'+q.lessonId+'-'+tipIndex++);break;
   case '?':k=6;parts[k]+=(study?'<details class="selfCheck"><summary dir="auto">'+studyInline(a)+'</summary>'+paragraph(b)+'</details>':'<details class="recall"><summary dir="auto">'+studyInline(a)+'</summary><p dir="auto">'+studyInline(b)+'</p></details>').replace('</details>',recallButton('rec'+q.lessonId+'-'+recIndex++)+'</details>');break;
   default:parts[k]+=paragraph(line);
  }
 }
 const figSrc=typeof i==='string'?i:(study?'study-'+i+'.svg':risk?'risk-'+i+'.svg':'finance-'+i+'.webp');
 const isWebp=figSrc.endsWith('.webp');
 const figW=isWebp?(typeof i==='string'?900:1200):600,figH=figSrc==='math-08-limits-deriv.svg'?482:isWebp?(typeof i==='string'?520:660):420;
 parts[0]+=topicFigure(q.lessonId)+'<figure class="referenceFigure"><img width="'+figW+'" height="'+figH+'" src="figures/'+esc(figSrc)+'" alt="'+esc(alt.replaceAll('*',''))+'"><figcaption>'+studyInline(caption)+'</figcaption>'+figureMath(figSrc)+'</figure>';
 parts[1]=diagramLink(q.lessonId)+parts[1];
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
 parts[7]+=closingText(q.lessonId);
 const past='<details class="oldDeck"><summary>کارت‌های مرور قبلی</summary>'+Lessons[t].cards.map(([front,back])=>'<details class="recall"><summary>'+studyInline(front)+'</summary><p>'+studyInline(back)+'</p></details>').join('')+'</details>';
 const toc=titles.map((v,n)=>ch(fa(n+1)+'  '+v,jump(n),'guideLink')).join('');
 return head(t,S[q.s]+' · جزوهٔ کنکور · '+fa(qs.length)+' سؤال',link('خلاصهٔ فصل و یادداشت‌ها',"go('lesson',"+q.s+","+q.b+")"))+
 '<section class="split '+(study?'studyGuide':'financeGuide')+'"><article class="card pad unitBody"><details class="miniGuide"><summary>فهرست این درسنامه</summary>'+toc+'</details>'+
 parts.map((part,n)=>'<section id="guide'+n+'"><h2><span>'+fa(n+1)+'</span>'+titles[n]+'</h2>'+part+'</section>').join('')+
 (study?past:'')+'</article><aside class="card pad"><div class="guideNav"><h3>مسیر مطالعه</h3>'+toc+'</div><h3>سؤال‌های این مبحث</h3><div class="unitQuestions">'+qs.map(z=>ch(fa(z.y)+' · '+fa(z.n),"go('practice','"+z.id+"')",'chip')).join('')+'</div>'+(study?'':past)+'</aside></section>';
}

// Expanded, accessible setting of compact diagram labels. Do not modify the guide data.
const diagramExpressions={
 "acct-43-partnership.svg": [
  "N×rate/(1+rate)"
 ],
 "econ-19-elasticity.svg": [
  "MR = P(1 − 1/|Ed|)"
 ],
 "econ-19-sd-welfare.svg": [
  "P = 24 − Q/3 • P = 4 + Q/2",
  "Es = 4/3"
 ],
 "econ-20-consumer-eq.svg": [
  "MRS = MUₓ/MUᵧ = Y/X = Pₓ/Pᵧ = ۲/۳",
  "۲/۳"
 ],
 "econ-20-prod-isoquant.svg": [
  "ε = MP/AP",
  "MRTS = MPₗ/MPₖ = w/r = ۶/۲ = ۳",
  "AVC = w/AP • MC = w/MP"
 ],
 "econ-21-monopoly-comp.svg": [
  "L = (P − MC)/P = (60 − 36)/60 = 0.4 = 1/|ε|"
 ],
 "econ-22-keynes-is.svg": [
  "k = 1/(1 − z) • (1 − c)/(1 − z)"
 ],
 "econ-23-islm-policy.svg": [
  "IS₀: i = 12 − Y/20 • LM₀: i = Y/20 • IS₁: i = 15 − Y/20"
 ],
 "econ-23-money-adas.svg": [
  "M/P"
 ],
 "fin-24-timeline.svg": [
  "P₃ = CF₄ / (k - g)"
 ],
 "fin-24-tvom.svg": [
  "PV(1+r)^t"
 ],
 "fin-26-capstruct.svg": [
  "D/V"
 ],
 "fin-27-gordon-growth.svg": [
  "E₁/k = ۵۰۰"
 ],
 "fin-29-eoq-miller-orr.svg": [
  "C* = √(2bT / i)",
  "H = 3Z* - 2L • E(C) = (4Z* - L)/3"
 ],
 "fin-30-dupont-growth.svg": [
  "D/E"
 ],
 "fin-31-risk-return.svg": [
  "CV = σ / E(R)",
  "CV(A) = 8 / 10 = 0.80",
  "CV(B) = 8 / 20 = 0.40"
 ],
 "math-08-integral-area.svg": [
  "۴/۳",
  "۴/۳ + ۴/۳ = ۸/۳",
  "CS=16/3",
  "CS = ∫₀² (20 − q² − 16) dq = ۱۶/۳"
 ],
 "math-08-limits-deriv.svg": [
  "−۱/۹",
  "(2x²+3)/(x−1)",
  "m = lim_{x→±∞} f(x)/x • b = lim_{x→±∞}[f(x) − mx]"
 ],
 "math-09-linear-systems.svg": [
  "(3−3t/2, 1+t/2, t)"
 ],
 "math-09-matrix-det.svg": [
  "Cⱼᵢ / det A",
  "(-1)^(i+j)",
  "−۲/۱۳",
  "det(A⁻¹)=1/det(A)"
 ],
 "math-10-continuous-dist.svg": [
  "σ=√(npq)",
  "1 − 1/k²"
 ],
 "math-10-discrete-dist.svg": [
  "σ²/μ = 1−p • σ²/μ = 1/p"
 ],
 "math-10-prob-bayes.svg": [
  "18/32 = 9/16",
  "wᵢ = pᵢ/(1−pᵢ) • wᵢ / Σwⱼ"
 ],
 "math-11-regression-corr.svg": [
  "b_yx = −1.2 • b_xy = −12/18 = −2/3 • R² = b_yx · b_xy = 0.80"
 ],
 "math-11-skew-box.svg": [
  "f/w",
  "Sk₂ = 3(μ − Me)/σ • B = (Q₃ + Q₁ − 2Q₂)/(Q₃ − Q₁) • γ₂ = μ₄/σ⁴ − 3"
 ],
 "math-12-sampling-ci.svg": [
  "Var(x̄) = (1 − n/N)·S²/n",
  "n = (zσ/d)²"
 ],
 "mgmt-15-process-vroom.svg": [
  "MPS = [(V + I + S) / 3] × A × F"
 ],
 "mgmt-17-strategy-portfolio.svg": [
  "tₑ = (O + 4M + P) / 6"
 ],
 "mgmt-18-comm-networks.svg": [
  "n(n − 1)/2"
 ],
 "risk-32-cal.svg": [
  "σ_p",
  "E(R_p)",
  "R_f"
 ],
 "risk-32-frontier.svg": [
  "σ_p",
  "E(R_p)"
 ],
 "risk-33-cml-sml.svg": [
  "σ_p"
 ],
 "risk-35-binomial-swap.svg": [
  "S_u = 120 • C_u = 20",
  "S_d = 80 • C_d = 0",
  "Δ = (20−0)/(120−80) = 0.5",
  "C₀ = (0.5×100) − 40/1.1"
 ],
 "risk-35-options-payoff.svg": [
  "S_T"
 ],
 "risk-35-strategies.svg": [
  "S_T"
 ],
 "risk-36-performance.svg": [
  "(Rp − Rf) / σp",
  "(Rp − H) / DD",
  "αp / σ(ep)"
 ],
 "risk-37-margin-short.svg": [
  "Margin = (P×N − L) / (P×N)",
  "P_call = L / [N × (1 − MMR)]",
  "Margin = (Cash − P×N) / (P×N)",
  "P_call = Cash / [N × (1 + MMR)]"
 ]
};
function figureMath(src){
 const lines=diagramExpressions[src];
 return lines?'<details class="figureMath"><summary>نمای درشت روابط شکل</summary><div dir="ltr">'+lines.map(v=>TarazMath.prose(v,true)).join('<br>')+'</div></details>':'';
}
