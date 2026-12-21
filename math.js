/* Static, offline mathematical typesetting for the Taraz notation.
   Only escaped tokens and fixed MathML tags are emitted. Source strings stay intact. */
'use strict';
globalThis.TarazMath=(()=>{
 const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
 const row=x=>'<mrow>'+x+'</mrow>';
 const sub='₀₁₂₃₄₅₆₇₈₉₊₋₌₍₎ₐₑₒₓₔₕₖₗₘₙₚₛₜᵢⱼᵣᵤᵥᵦᵧᵨᵩᵪ';
 const sup='⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻⁼⁽⁾ᵃᵇᶜᵈᵉᶠᵍʰⁱʲᵏˡᵐⁿᵒᵖʳˢᵗᵘᵛʷˣʸᶻᵀᴸᵁ';
 const ascii=x=>x.replaceAll('ᵧ','y').normalize('NFKC').replaceAll('−','-');
 const top=/^(?:=|≈|≠|≤|≥|→|⇒|⇔|<|>|≡|∝|,|;|:|←|∈|∉)$/;
 const plus=/^[+−±∓]$/;
 const attr=(name,body)=>'<'+name+'>'+body+'</'+name+'>';
 const mo=v=>'<mo>'+esc(v)+'</mo>';
 const atom=x=>/^\d|^[۰-۹]/.test(x)?attr('mn',esc(x)):
   /^[A-Za-zΑ-ω∂ℝℕℤ∞ŷȳ]/u.test(x)?'<mi mathvariant="normal">'+esc(x)+'</mi>':
   /^[آ-ی]/.test(x)?'<mtext dir="rtl">'+esc(x)+'</mtext>':mo(x);
 const frac=(n,d)=>'<mfrac>'+row(n)+row(d)+'</mfrac>';
 const tokenRE=new RegExp('['+sub+']+|['+sup+']+|[0-9۰-۹]+(?:[.٫][0-9۰-۹]+)?|[a-zA-Z]+[\\u0300-\\u036f]*|[آ-ی‌]+|[^\\s]','gu');
 const parts=x=>x.replaceAll('\\','∖').replaceAll('sqrt(','√(').replaceAll('∣','|').replaceAll('-','−').replaceAll("'",'′').replaceAll('÷','/').replaceAll('Σ','∑').replace(/\b(R)([fm])\b/g,'$1_$2').match(tokenRE)||[];
 const open={'(':')','[':']','{':'}','⌊':'⌋','⌈':'⌉'};
 function compile(s){
  const ts=parts(s);
  function isAbs(end){
   if(end==='|'||ts[i]==='_')return false;
   let depth=0;
   for(let j=i;j<ts.length;j++){
    const x=ts[j];
    if(x==='|'&&!depth)return true;
    if(Object.hasOwn(open,x))depth++;
    if([')',']','}'].includes(x)&&--depth<0)return false;
   }
   return false;
  }
  let i=0;
  function group(end,depth){
   if(depth>35)throw Error('nesting');
   const items=[];
   while(i<ts.length&&(!end||ts[i]!==end)){
    let x=ts[i++],v,inner,kind='term';
    if(Object.hasOwn(open,x)||x==='|'&&isAbs(end)){
     const close=open[x]||'|';
     const a=group(close,depth+1),closed=ts[i]===close;
     if(closed)i++;
     inner=join(a);
     const rows=a.filter(t=>t.x==='[');
     if(closed&&x==='['&&rows.length&&a.every(t=>t.x==='['||t.x===',')){
      inner=attr('mtable',rows.map(t=>attr('mtr',t.cells.map(c=>attr('mtd',row(c))).join(''))).join(''));
     }
     const cells=[''];
     for(const t of a)if(t.x===',')cells.push('');else cells[cells.length-1]+=t.v;
     v=row(mo(x)+inner+(closed?mo(close):''));
     items.push({x,v,inner,cells});continue;
    }
    if(x==='_'||x==='^'||sup.includes(x[0])||sub.includes(x[0])||x==='*'&&items.length&&(!ts[i]||/^[_=,)+×/\]}−<>]$/.test(ts[i]))){
     const isSub=x==='_'||sub.includes(x[0]),base=items.at(-1);
     let arg='';
     if(x==='_'||x==='^'){
      const next=ts[i];
      if(next==='{'||x==='^'&&next==='('){
       i++;arg=join(group(open[next],depth+1));if(ts[i]===open[next])i++;
      }else if(next){
       if(next==='−'||next==='+')arg+=mo(ts[i++]);
       if(ts[i])arg+=atom(ts[i++]);
       if(isSub&&ts[i]===','&&ts[i+1]==='i'){arg+=mo(',')+atom('i');i+=2}
      }
     }else arg=x==='*'?mo('∗'):parts(ascii(x)).map(atom).join('');
     if(!arg)continue;
     if(!base){items.push({x:'',v:row(arg)});continue}
     base.plain??=base.v;
     const k=isSub?'lo':'hi';
     base[k]=(base[k]?base[k]+'<mspace width="0.18em"/>':'')+arg;
     const under=['lim','∑','∏'].includes(base.x);
     const tag=base.lo&&base.hi?(under?'munderover':'msubsup'):base.lo?(under?'munder':'msub'):(under?'mover':'msup');
     base.v=attr(tag,base.plain+(base.lo?row(base.lo):'')+(base.hi?row(base.hi):''));
     continue;
    }
    if(top.test(x)||x==='|')kind='cmp';
    if(plus.test(x))kind='add';
    if(/^[×·⋅*]$/.test(x))kind='mul';
    if(x==='/')kind='div';
    if(x==='∫'||x==='∑'||x==='∏'||x==='lim')kind='big';
    if(x==='√'||x==='∛'||x==='∜')kind='root';
    if(x==='½'||x==='¼'||x==='¾')v=frac(atom(x==='¾'?'3':'1'),atom(x==='½'?'2':'4'));
    else v=atom(x==='*'?'×':x==='~'?'∼':x);

    if(/^[A-Za-z]{2,}$/.test(x)&&/^[A-Za-z]{2,}$/.test(items.at(-1)?.x||''))items.push({x:' ',v:'<mspace width="0.25em"/>'});
    items.push({x,v,kind});
   }
   for(let n=items.length-2;n>=0;n--){
    const a=items[n],b=items[n+1];
    if(a.x==='lim'&&b.x==='('&&b.inner.includes('→')){
     a.v=attr('munder',a.v+row(b.inner));items.splice(n+1,1);
    }else if(a.kind==='root'){
     const take=/^(min|max|ln|cos|sin|exp)$/.test(b.x)&&items[n+2]?.x==='('?2:1;
     const rad=take===1&&b.x==='('&&!b.plain?b.inner:join(items.slice(n+1,n+1+take));
     a.v=a.x==='√'?attr('msqrt',row(rad)):attr('mroot',row(rad)+atom(a.x==='∛'?'3':'4'));
     a.kind='term';items.splice(n+1,take);
    }
   }
   // Division groups adjacent factors. Explicit arithmetic and relations delimit terms.
   const stop=t=>!t||['add','mul','cmp','div','big'].includes(t.kind)||/^[∪∩∧∨]$/.test(t.x);
   for(let n=0;n<items.length;n++){
    if(items[n].kind!=='div')continue;
    let l=n,r=n+1;
    while(l&&!stop(items[l-1]))l--;
    if(items[r]?.kind==='add')r++;
    if(items[r]?.kind==='big')r++;
    while(!stop(items[r])){
     if(r>n+1&&/^(dx|dt|du|dy|dq|dz|dk|dθ|dP|dQ|share)$/.test(items[r].x))break;
     r++;
    }
    if(l===n||r===n+1){items[n].v=mo('÷');continue}
    const numerator=join(items.slice(l,n)),denominator=join(items.slice(n+1,r));
    items.splice(l,r-l,{x:'frac',v:frac(numerator,denominator)});n=l;
   }
   return items;
  }
  function join(a){return a.map(t=>t.v).join('')}
  const a=group('',0),chunks=[''];
  for(let k=0;k<a.length;k++){
   const t=a[k],p=a[k-1];
   if(k&&k<a.length-1&&(t.kind==='cmp'||t.kind==='add'&&!['cmp','add','mul','big'].includes(p?.kind)||t.kind==='mul'&&s.length>35)){
    if(t.x===','||t.x===':'){chunks[chunks.length-1]+=t.v;chunks.push('');continue}
    chunks.push('');
   }
   chunks[chunks.length-1]+=t.v;
  }
  return chunks.filter(Boolean).map(c=>'<math dir="ltr" xmlns="http://www.w3.org/1998/Math/MathML">'+row(c)+'</math>').join('');
 }
 const formula=s=>'<span class="tm" dir="ltr" data-expr="'+esc(s)+'">'+compile(s)+'</span>';
 const scientific=/[=×÷^_√∛∜∫≥≤Σ∑∏≠±≈∞⇒⇔→∂∇∈∪∩²³¹⁰₀-ₜ⁴-⁹ᵃ-ᵿα-ωΔΩΛ]|[0-9۰-۹A-Za-z)]\s*[+−]\s*[\dA-Za-z(۰-۹]|\[\[|\b(?:lim|ln|log|exp|sin|cos|tan|det|Var|Cov|sqrt)\b|[A-Za-z]\([^)]+\)|\d!|\d%/u;
 function isMath(s){
  if(/V[123]\b/.test(s)&&/could|have|would/.test(s))return false;
  if(!/[0-9۰-۹Α-ωA-Za-z∫∑√∞]/.test(s))return false;
  if(/(?:dy|dx|dt)\/(?:dy|dx|dt)/.test(s))return true;
  if(/\b[a-z]{3,} [a-z]{2,}\b/i.test(s)&&!/[=×_∫Σ^√]/.test(s))return false;
  if(/^(?:S\+V|V₁|\+ V₁|E\/I|S\/N|T\/F|J\/P|CE\+RO|AC\+RO|AC\+AE|CE\+AE|(?:\()?CFFA\s*\/\s*FCFF\)?|IAS 7 \/ IFRS|IFRS \/ IAS 7)$/.test(s))return false;
  if(/^[A-Za-z]+\s*\/$/.test(s))return false;
  if(!/_{2,}/.test(s)&&/[²³¹⁰₀-ₜ⁴-⁹ᵃ-ᵿ]/.test(s))return true;
  if(/^(?:1[34]\d\d-\d{1,3}|۱[۳۴][۰-۹]{2}-[۰-۹]{1,3})(?:\s*[/،,]\s*(?:1[34]\d\d-\d{1,3}|۱[۳۴][۰-۹]{2}-[۰-۹]{1,3}))*$/.test(s))return false;
  if(!/[\d۰-۹=×÷^_√∫α-ωΔΣ≥≤±]/.test(s)&&/[a-z]{2}/.test(s)&&!/(?:ln|lim|log|sin|cos|tan|det|dx|dy|dt|dQ|dP)\b/.test(s))return false;
  if(/_{2,}/.test(s))return false;
  if(scientific.test(s)||/\d\s+-\s+\d/.test(s))return true;
  if(s.includes('/')&&!/^[a-zA-Z]{3,}\s*\/\s*[a-zA-Z]{3,}$/.test(s))return /[\d۰-۹A-Z()]|\b[a-z]\s*\/\s*[a-z]\b/.test(s)&&!/[a-z]{4,}\s*\/\s*[a-z]{4,}/.test(s);
  return /^(?:[a-zA-Z]|\d+)(?:\*|′|')$|^\[.+,.+\]$/.test(s);
 }
 // Isolate prose around unmarked equations. Keep exam IDs, English cloze blanks
 // and natural-language alternatives outside the mathematical grammar.
 const runs=/[\x20-\x7e۰-۹٫٪،Α-ω\u0300-\u036f\u1d00-\u1dff\u2070-\u209f\u2190-\u22ff²³¹½¼¾×÷′″ŷȳ⌊⌋⌈⌉…±]+/gu;
 function prose(s,forced=false){
  if(/\b[A-Za-z]{3,} [A-Za-z]{2,}\b/.test(s)&&!/[آ-ی=×_∫Σ^√]/.test(s)){
   return esc(s).replace(/\b[0-9]+\/[0-9]+\b/g,x=>formula(x));
  }
  return s.split(/(\s*•\s*)/).map(part=>{
   if(part.includes('•'))return '<br>';
   if(forced&&!/[آ-ی]/.test(part))return formula(part.trim());
   if(forced&&/_(?:\{)?[آ-ی]/.test(part))return formula(part.trim());
   let out='',prev=0;
   for(const m of part.matchAll(runs)){
    out+=esc(part.slice(prev,m.index));prev=m.index+m[0].length;
    let raw=m[0],a=raw.trim().replace(/^[،؛:,.]+\s*|[،؛:,.]+$/g,'').trim();
    if(a.startsWith('(')&&!a.includes(')'))a=a.slice(1).trim();
    if(a.endsWith(')')&&!a.includes('('))a=a.slice(0,-1).trim();
    if(!a||!isMath(a)||/^[=+−→×÷]+$/.test(a)||/^\([۰-۹]+\)$/.test(a)){out+=esc(raw);continue}
    const at=raw.indexOf(a);
    out+=esc(raw.slice(0,at))+formula(a)+esc(raw.slice(at+a.length));
   }
   return out+esc(part.slice(prev));
  }).join('');
 }
 function marked(s){
  if(/_[آ-ی]/.test(s)){
   const pat=/(F_\{α\/2\}\([^)]*\)|(?:df|MPS|\(O \/ I\))_[آ-ی‌]+(?: مقایسه)?(?:\s*=.*)?)/g;
   return s.split(pat).map((a,i)=>i%2?formula(a):prose(a)).join('');
  }
  if(/^(?:P\(شب|E\(Y∣|σسال)/.test(s))return formula(s);
  if(/[آ-ی]/.test(s))return prose(s);
  if(/[a-z]{3,} .+ [a-z]{3,}/i.test(s)&&!/[=×βΣ_]/.test(s))return '<bdi dir="ltr">'+prose(s)+'</bdi>';
  return isMath(s)?prose(s,true):'<bdi dir="ltr">'+esc(s)+'</bdi>';
 }
 function inline(s,solution=false){
  const re=solution?/~([^~]+)~/g:/`([^`]+)`|\*\*(.+?)\*\*/g;
  let out='',prev=0;
  for(const m of String(s).matchAll(re)){
   out+=prose(s.slice(prev,m.index))+(m[2]?'<strong>'+inline(m[2])+'</strong>':marked(m[1]));
   prev=m.index+m[0].length;
  }
  return out+prose(s.slice(prev));
 }
 return {inline,prose,formula,marked};
})();
// Natural wrapping happens only between top-level terms. Scale individual
// indivisible terms (e.g. matrices) only if wider than their container.
if(typeof ResizeObserver!=='undefined'){
 const resizing=new Map();
 const fit=box=>{
  if(!box.isConnected||!box.clientWidth)return;
  const max=box.getBoundingClientRect().width;
  for(const m of box.children){
   const normal=m.getBoundingClientRect().width/(parseFloat(m.style.zoom)||1);
   if(normal<=max+.5&&!m.style.zoom)continue;
   const z=normal<=max+.5?1:Math.max(.05,(max-1)/Math.max(1,normal));
   if(Math.abs(z-(parseFloat(m.style.zoom)||1))>.004)resizing.set(m,z.toFixed(4));
  }
 };
 const nodes=new Set();
 const flush=()=>{for(const [m,z] of resizing){m.parentElement?.classList.add("fitted");m.style.zoom=z}resizing.clear()};
 const watch=new ResizeObserver(entries=>{for(const {target} of entries)fit(target);flush()});
 const add=el=>{if(!nodes.has(el)){nodes.add(el);watch.observe(el)}};
 const scan=el=>{if(el.nodeType===1){if(el.matches('.tm'))add(el);else el.querySelectorAll('.tm').forEach(add)}};
 new MutationObserver(records=>{
  let removed=false;
  for(const r of records){
   for(const el of r.addedNodes)scan(el);
   if(r.removedNodes.length)removed=true;
  }
  if(removed)for(const el of nodes)if(!el.isConnected){watch.unobserve(el);nodes.delete(el)}
 }).observe(document.body,{childList:true,subtree:true});
 scan(document.body);
 document.fonts.addEventListener('loadingdone',()=>{nodes.forEach(fit);flush()});
}
