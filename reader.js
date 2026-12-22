'use strict';
// Both the lesson and the reference view use the same equation and explanation.
function splitRelation(line){
 const cut=line.replace(/`[^`]+`/g,t=>' '.repeat(t.length)).lastIndexOf('|');
 return cut>0?[line.slice(1,cut),line.slice(cut+1)]:[line.slice(1),''];
}
function relationCard([eq,note],title='',action=''){
 const label=title?'<b>'+esc(title)+'</b>':'<b>رابطه</b>';
 return `<div class="relation eqCard">
 <div class="eqHead">${label}<button class="expandEq" onclick="enlargeEquation(this)" aria-label="بزرگ‌نمایی فرمول">${ic('zoom',18)}</button></div>
 <div dir="ltr" class="equations">${TarazMath.prose(eq,true)}</div>
 ${note?studyParagraph(note):''}${action}</div>`;
}
function enlargeEquation(target){
 const card=target.closest('.eqCard');
 const group=card?.querySelector('.equations')||target;
 const note=card?[...card.querySelectorAll(':scope > p')].map(p=>p.outerHTML).join(''):'';
 const content=group.cloneNode(true);
 content.querySelectorAll('.mathPan').forEach(pan=>pan.replaceWith(pan.firstElementChild));
 content.querySelectorAll('math').forEach(m=>m.removeAttribute('style'));
 content.querySelectorAll('.fitted').forEach(m=>m.classList.remove('fitted'));
 pop(`<div class="row"><h2>${esc(card?.querySelector('.eqHead b').textContent||'نمای فرمول')}</h2>${closeBtn}</div>
 <div class="lens" dir="ltr" tabindex="0">${content.outerHTML}</div>
 <div class="panHelp" hidden>
 <button class="ghost" aria-label="حرکت به راست" onclick="panFormula(1)">${ic('back')}</button>
 برای دیدن ادامه، فرمول را جابه‌جا کن
 <button class="ghost" aria-label="حرکت به چپ" onclick="panFormula(-1)">${ic('arrow')}</button></div>
 <div class="magnification"><button class="ghost" aria-label="کوچک‌نمایی" onclick="sizeEquation(-1)">−</button>
 <output dir="ltr"></output><button class="ghost" aria-label="بزرگ‌نمایی" onclick="sizeEquation(1)">+</button></div>${note}`,'mathDialog');
 sizeEquation(0);
 const lens=modal.querySelector('.lens');
 const sizing=new ResizeObserver(updatePan);
 sizing.observe(lens);
 modal.addEventListener('close',()=>sizing.disconnect(),{once:true});
}
function panFormula(direction){
 const panel=modal.querySelector('.lens');
 panel.scrollLeft+=direction*panel.clientWidth*.72;
}
function updatePan(){
 const panel=modal.querySelector('.lens');
 if(panel)modal.querySelector('.panHelp').hidden=panel.scrollWidth<=panel.clientWidth+1;
}
function sizeEquation(step){
 const panel=modal.querySelector('.lens'),ctrl=modal.querySelector('.magnification');
 const n=Math.min(10,Math.max(4,Number(panel.dataset.scale||6)+step));
 panel.dataset.scale=n;
 panel.style.fontSize=(n/4)+'rem';
 ctrl.querySelector('output').textContent=fa(n*25)+'٪';
 ctrl.firstElementChild.disabled=n===4;
 ctrl.lastElementChild.disabled=n===10;
 updatePan();
}
let referenceData;
function formulaIndex(){
 if(referenceData)return referenceData;
 const records=[];
 for(const s of order)for(const id of courseTopics(s)){
  const title=lessonNames[id], guide=StudyGuides[id]||FinanceGuides[title]||RiskGuides[title];
  let index=0;
  for(const line of guide?.[5]||[]){
   if(!line.startsWith('='))continue;
   const pair=splitRelation(line);
   records.push({id,s,title,index:index++,pair,key:TarazStudy.normalize([title,S[s],...pair,...codes(pair.join(' ')).map(t=>meaning(id,t)?.[1])].join(' '))});
  }
 }
 referenceData=records;
 return records;
}
function formulas(){
 if(u.exam&&!u.exam.helpers)return head('فرمول‌ها')+empty('در این آزمون ابزارهای کمکی غیرفعال‌اند. '+link('ادامهٔ آزمون',"go('test')"));
 const subjects=new Set(formulaIndex().map(r=>r.s));
 return head('مرور فرمول‌ها','روابط درسنامه با توضیح و امکان بزرگ‌نمایی',btn(ic(7)+' ماشین حساب مالی','openTools()'))+
 `<div class="finder card"><label>${ic('search',21)}<input id="eqSearch" type="search" aria-label="جست‌وجوی فرمول" placeholder="جست‌وجوی فرمول یا مبحث، مثلاً NPV یا مشتق" oninput="filterFormulas()"></label>
 <select id="eqCourse" aria-label="انتخاب درس" onchange="filterFormulas()"><option value="">همهٔ درس‌ها</option>
 ${[...subjects].map(s=>`<option value="${s}">${esc(S[s])}</option>`).join('')}</select></div>
 <div class="row"><span role="status" id="eqCount"></span>${link('پاک کردن فیلترها',"resetFormulas()")}</div>
 <section class="formulaGrid" id="eqResults"></section>`;
}
function resetFormulas(){
 $('#eqSearch').value=$('#eqCourse').value='';
 filterFormulas();
}
let lastLibrary;
function rememberLibrary(){
 if(!$('#eqSearch'))return;
 lastLibrary={q:$('#eqSearch').value,subject:$('#eqCourse').value,n:$('#eqResults').children.length,y:scrollY};
}
addEventListener('scroll',()=>{if(page==='formulas'&&lastLibrary&&$('#eqSearch'))lastLibrary.y=scrollY},{passive:true});
function filterFormulas(offset=0,limit=12){
 const term=TarazStudy.normalize($('#eqSearch').value),subject=$('#eqCourse').value;
 const results=formulaIndex().filter(r=>(subject===''||+subject===r.s)&&r.key.includes(term));
 $('#eqCount').textContent=fa(results.length)+' گروه فرمول';
 const host=$('#eqResults');
 if(!offset)host.replaceChildren();
 $('#moreEquations')?.remove();
 const batch=results.slice(offset,offset+limit);
 const markup=batch.map(r=>relationCard(r.pair,r.title,
  link('مشاهده در درسنامه '+ic('arrow',16),`go('unit',${r.id},${r.index})`))).join('')||empty('فرمولی پیدا نشد. نام مبحث یا نماد دیگری را جست‌وجو کن.');
 host.insertAdjacentHTML('beforeend',markup);
 if(offset+batch.length<results.length)host.insertAdjacentHTML('afterend','<button id="moreEquations" class="ghost full" onclick="filterFormulas('+(offset+batch.length)+')">نمایش ۱۲ گروه بعدی</button>');
 attachLegends(host,batch,offset);rememberLibrary();
 if(offset){host.children[offset].querySelector('.expandEq').focus({preventScroll:true});host.children[offset].scrollIntoView({block:'center'})}
}
function readerView(name,args){
 if(name==='planner')showFuture();
 ensureHeadings(name);
 if(name==='formulas'&&$('#eqSearch')){
  const prev=lastLibrary;
  if(prev){$('#eqSearch').value=prev.q;$('#eqCourse').value=prev.subject}
  filterFormulas(0,Math.max(12,prev?.n||0));
  if(prev?.y)requestAnimationFrame(()=>requestAnimationFrame(()=>{if(page==='formulas')scrollTo({top:prev.y,behavior:'instant'})}));
 }
 if(name!=='unit')return;
 explainUnit(+args[0]);
 const cards=[...root.querySelectorAll('.eqCard')];
 cards.forEach((card,i)=>card.querySelector('b').textContent='رابطهٔ '+fa(i+1));
 if(!cards.length)return;
 const heading=root.querySelector('.heading');
 heading.insertAdjacentHTML('beforeend',ch(ic('formulas',17)+' فرمول‌های مبحث',"jumpTo('guide2')",'ghost toEquations'));
 const target=cards[Number(args[1])];
 if(target)requestAnimationFrame(()=>{if(target.isConnected)target.scrollIntoView({block:'center'})});
}
document.addEventListener('click',event=>{
 const expr=event.target.closest('.tm');
 if(!expr||modal.open||expr.closest('button,a,summary,label')||!getSelection().isCollapsed)return;
 enlargeEquation(expr);
});