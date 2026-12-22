'use strict';
function cleanText(s){
 const t=String(s);
 const balanced=(t.match(/\*\*/g)||[]).length%2?t.replace(/\*\*(?=میدان متلاطم|تکنیک گروه اسمی|چانه‌زنی تلفیقی\/ترکیبی|خوشه‌ای \(.Cluster)/,''):t;
 return balanced.replace(/([۰-۹]+(?:٫[۰-۹]+)?)\s*•\s*/g,'$1 ـ ');
}
function meaning(id,term){return teaching.gloss[id+':'+term]||teaching.gloss[term]}
function codes(text){return [...new Set(text.match(/(?<![A-Za-z])(?:[A-Z]{2,}|VaR|CapEx|Dep|Inv|Rev|Cov|Var)(?![A-Za-z])/g)||[])]}
function termsHTML(id,terms){
 return terms.filter(t=>meaning(id,t)).map(t=>{
 const [eng,faName]=meaning(id,t);
 return '<div class="wordDef"><bdi dir="ltr">'+esc(t)+'</bdi> <strong>'+esc(faName)+'</strong> <bdi dir="ltr" lang="en">'+esc(eng)+'</bdi></div>';
 }).join('');
}
function openingText(id,title,lines){
 const map=lines.filter(l=>l[0]==='#').slice(0,3).map(l=>l.slice(1).replace(/^[۰-۹٫]+\s*•\s*/,'') .trim());
 const words=codes(lines.join(' ')).filter(t=>meaning(id,t));
 return (id===27?termsHTML(id,['P/E']):'')+'<div class="orientation"><h3>چرا این مبحث مهم است؟</h3><p>'+esc(teaching.intro[id][0])+'</p><h4>نقشهٔ مطالعه</h4><ol>'+map.map(t=>'<li>'+studyInline(t)+'</li>').join('')+'<li>حل مثال و بررسی دلیل پاسخ</li></ol></div>'+
 (words.length?'<details class="unitWords"><summary>واژه‌نامهٔ این مبحث · '+fa(words.length)+' اصطلاح</summary>'+termsHTML(id,words)+'</details>':'');
}
function closingText(id){
 return '<div class="takeaways"><h3>اگر فقط سه چیز یادت بماند</h3><ol>'+teaching.recap[id].map(s=>'<li>'+esc(s)+'</li>').join('')+'</ol></div>';
}
function calculationSteps(id){
 const steps=teaching.examples[id];if(!steps)return '';
 const list=parts=>'<ol>'+parts.map(t=>'<li>'+studyInline(t)+'</li>').join('')+'</ol>';
 return '<h4>محاسبهٔ مثال اول</h4>'+list(steps.first)+'<h4>مثال دوم · '+esc(steps.title)+'</h4>'+studyParagraph(steps.problem)+list(steps.second)+'<p><strong>دام کنکوری</strong> '+esc(steps.trap)+'</p>';
}
function extension(id){
 const extra=teaching.deep[id];if(!extra)return '';
 return '<div class="extended"><h3>'+esc(extra[0])+'</h3>'+studyParagraph(extra[1])+'<h4>مثال عددی و کنترل نتیجه</h4>'+studyParagraph(extra[2])+calculationSteps(id)+'</div>';
}
function legend(card,id,index){
 const raw=[...card.querySelectorAll('.equations .tm')].map(el=>el.dataset.expr).join(' ');
 const defs=termsHTML(id,codes(raw));
 const text=teaching.symbols[id]?.[index]||'';
 if(defs||text)card.querySelector('.equations').insertAdjacentHTML('afterend','<details class="meaning"><summary>معنی نمادها</summary>'+defs+'<div>'+esc(text)+'</div></details>');
}
function termNote(text,id){
 const defs=termsHTML(id,codes(text));
 return defs?'<details class="meaning"><summary>راهنمای اصطلاحات</summary>'+defs+'</details>':'';
}
function attachLegends(host,batch,offset){batch.forEach((r,i)=>legend(host.children[offset+i],r.id,r.index))}
function splitProse(body){
 // Only break at punctuation within plain text, preserving strong, formula and link boundaries.
 for(const block of body.querySelectorAll('p,li')){
  if(block.textContent.length<250)continue;
  const walker=document.createTreeWalker(block,NodeFilter.SHOW_TEXT);
  const nodes=[];while(walker.nextNode())if(!walker.currentNode.parentElement.closest('.tm,bdi,button,summary'))nodes.push(walker.currentNode);
  let since=0;
  for(const node of nodes){
   const parts=node.data.split(/(?<=[؛؟.،])(?=\s)/u),fragment=new DocumentFragment();
   for(let i=0;i<parts.length;i++){
    const text=parts[i];since+=text.length;fragment.append(text);
    if(since>=145&&i<parts.length-1){fragment.append(document.createElement('br'));since=0}
   }
   node.replaceWith(fragment);
  }
 }
}
function explainUnit(id){
 const body=root.querySelector('.unitBody');if(!body)return;
 for(const m of body.querySelectorAll('.studyTable .tm')){
  if(/^(\[n!|s_p² =|Z = \(p̂₁|\[\(n−1\)s²|MPS = \[|min\(\(2\/n)/.test(m.dataset.expr))m.closest('.studyTable').classList.add('richMath');
 }
 if((id>=2&&id<=7)||(id>=13&&id<=18))splitProse(body);
 body.querySelectorAll('.eqCard').forEach((c,i)=>legend(c,id,i));
 // Insert the complete term before its first occurrence, without splitting math or quiz text.
 if(id===27){
  const h=[...body.querySelectorAll('h3,h4')].find(x=>x.textContent.includes('گوردون'));
  if(h)h.insertAdjacentHTML('beforebegin','<aside class="firstWords">'+termsHTML(id,['P/E'])+'</aside>');
 }
 const seen=new Set();
 for(const el of body.querySelectorAll('h3,h4,p,li,.studyTable,table,figure,.eqCard,.tryIt,.selfCheck,.recall,.sample')){
  if(el.closest('.unitWords,.meaning,.stepList,.oldDeck')||el.parentElement.closest('li,.studyTable,table,figure,.eqCard,.tryIt,.selfCheck,.recall'))continue;
  const raw=[...el.querySelectorAll('.tm')].map(m=>m.dataset.expr).join(' ')+' '+el.textContent+' '+(el.querySelector('img')?.alt||'');
  const fresh=codes(raw).filter(t=>meaning(id,t)&&!seen.has(t));
  if(!fresh.length)continue;
  fresh.forEach(x=>seen.add(x));
  const box=el.closest('ul,ol,.studyTable,.compareBox')||el;
  box.insertAdjacentHTML('beforebegin','<aside class="firstWords">'+termsHTML(id,fresh)+'</aside>');
 }
}
function ensureHeadings(name){
 if(!root.querySelector('h1'))root.insertAdjacentHTML('afterbegin','<h1 class="routeTitle">'+esc(({practice:'تمرین سؤال',session:'جلسهٔ مطالعه',test:'آزمون',flash:'مرور کارت‌ها',answers:'بررسی پاسخ‌ها'})[name]||document.title)+'</h1>');
 for(const el of root.querySelectorAll('button'))if(!el.textContent.trim()&&!el.hasAttribute('aria-label'))el.setAttribute('aria-label',el.title||el.querySelector('img')?.alt||'نمایش جزئیات');
}
function ankiText(v){
 const div=document.createElement('div');
 div.innerHTML=TarazMath.inline(String(v),true);
 function read(n){
  if(n.nodeType===3)return n.data;
  const a=Array.from(n.childNodes,read),j=a.join('');
  switch(n.localName){
   case 'mfrac':if(n.getAttribute('linethickness')==='0')return 'C('+a[0]+','+a[1]+')';return '('+a[0]+') ÷ ('+a[1]+')';
   case 'msup':case 'mover':
    if(/^[′″]+$/.test(a[1]))return a[0]+a[1];
    if(a[1]==='∗')return a[0]+' ستاره ';
    return a[0]+' به توان ('+a[1]+')';
   case 'msub':case 'munder':return a[0]+' با شاخص ('+a[1]+')';
   case 'msubsup':case 'munderover':return a[0]+' با شاخص ('+a[1]+') و حد بالا یا توان ('+a[2]+')';
   case 'msqrt':return '√('+j+')';
   case 'mroot':return 'ریشهٔ مرتبهٔ '+a[1]+' از ('+a[0]+')';
   case 'mspace':case 'br':return ' ';
   case 'mtr':return '['+a.join('، ')+']';
   default:return j;
  }
 }
 return read(div).normalize('NFKC').replace(/[\t\r\n]+/g,' ').replaceAll('~','').replaceAll('_',' ').replaceAll('^',' به توان ').replace(/[∗*]/g,' بهینه ').replaceAll('`','');
}
