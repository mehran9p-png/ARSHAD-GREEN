/* Static, offline mathematical typesetting for the Taraz notation.
   Only escaped tokens and fixed MathML tags are emitted. Source strings stay intact. */
'use strict';
globalThis.TarazMath=(()=>{
 const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
 const row=x=>'<mrow>'+x+'</mrow>';
 const sub='₀₁₂₃₄₅₆₇₈₉₊₋₌₍₎ₐₑₒₓₔₕₖₗₘₙₚₛₜᵢⱼᵣᵤᵥᵦᵧᵨᵩᵪ';
 const sup='⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻⁼⁽⁾ᵃᵇᶜᵈᵉᶠᵍʰⁱʲᵏˡᵐⁿᵒᵖʳˢᵗᵘᵛʷˣʸᶻᵀᴸᵁ';
 const ascii=x=>x.replaceAll('ᵧ','y').normalize('NFKC').replaceAll('−','-');
 const top=/^(?:،|=|≈|≠|≤|≥|→|⇒|⇔|<|>|≡|∝|,|;|:|←|∈|∉)$/;
 const plus=/^[+−±∓]$/;
 const attr=(name,body)=>'<'+name+'>'+body+'</'+name+'>';
 const mo=v=>'<mo>'+esc(v)+'</mo>';
 const atom=x=>/^\d|^[۰-۹]/.test(x)?attr('mn',esc(x)):
   /^[A-Za-zΑ-ω∂ℝℕℤ∞ŷȳ]/u.test(x)?'<mi mathvariant="normal">'+esc(x)+'</mi>':
   /^[آ-ی]/.test(x)?'<mtext dir="rtl">'+esc(x)+'</mtext>':mo(x);
 const frac=(n,d)=>'<mfrac>'+row(n)+row(d)+'</mfrac>';
 const tokenRE=new RegExp('['+sub+']+|['+sup+']+|[0-9۰-۹]{1,3}(?:,[0-9۰-۹]{3})+(?![0-9۰-۹])(?:[.٫][0-9۰-۹]+)?|[0-9۰-۹]+(?:[.٫][0-9۰-۹]+)?|[a-zA-Z]+[\\u0300-\\u036f]*|[ء-غف-يپچژگکۀی‌ًَُِٔ]+(?: +[ء-غف-يپچژگکۀی‌ًَُِٔ]+)*|[^\\s]','gu');
 // Preserve an explicit break between adjacent factors such as N P and w_A w_B.
 const parts=x=>x.replace(/([a-zA-ZΑ-ω₀-₉ᵢᵣ²³)])\s+(?!d[xytuqzkPQ]\b)(?=[a-zA-ZΑ-ω])/gu,'$1␣').replaceAll('\\','∖').replaceAll('sqrt(','√(').replaceAll('∣','|').replaceAll('-','−').replaceAll("'",'′').replaceAll('÷','/').replaceAll('Σ','∑').replaceAll('Π','∏').replace(/\b(R)([fm])\b/g,'$1_$2').match(tokenRE)||[];
 const open={'(':')','[':']','{':'}','⌊':'⌋','⌈':'⌉'};
 function compile(s){
  // Continuation rows inside a single numerator or bracketed sum.
  const stacked=rows=>'<mtable columnalign="left" rowspacing="0.22em">'+rows.map(r=>'<mtr><mtd>'+row(r)+'</mtd></mtr>').join('')+'</mtable>';
  // Source-specific notation. Both directions are evaluated separately.
  const ts=parts(s.replace(/^([mb]\s*=\s*)lim(?=\s*f\(x\)\/x|\s*\[f\(x\)\s*[−-]\s*mx\])/g,'$1lim_{x→∞} ')

   // These means are over all n data points.
   .replaceAll('H = n/Σ(1/x) ≤ G = (∏x)^{1/n} ≤ A = Σx/n','H = n/Σ_{i=1}^n(1/xᵢ) ≤ G = (∏_{i=1}^n xᵢ)^{1/n} ≤ A = Σ_{i=1}^n xᵢ/n')
   .replaceAll('Σ C(n, k) a^{n−k} bᵏ','Σ_{k=0}^n C(n, k) a^{n−k} bᵏ')
   .replace(/lim (?=aₙ|bₙ|[|∣]a)/g,'lim_{n→∞} ')
   .replace(/lim 2\/x · ln\(1\+4x\)/g,'lim_{x→0} 2/x · ln(1+4x)')
   .replace(/Chebyshev:\s*≥/g,'Chebyshev: P(|X−μ|<kσ)≥')
   .replace(/Mult\(n; p₁\.\.pₖ\)/g,'Mult(n; p₁,…,pₖ)')
   .replace(/[۰-۹]/g,c=>String(c.charCodeAt(0)-1776)).replaceAll('٫','.'));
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
    if(x==='␣'){items.push({x:' ',v:'<mspace width="0.18em"/>'});continue}
    if(Object.hasOwn(open,x)||x==='|'&&isAbs(end)){
     const close=open[x]||'|';
     const a=group(close,depth+1),closed=ts[i]===close;
     if(closed)i++;
     inner=join(a);
     if(a.length>=5&&((s.startsWith('π₁ = [30')&&x==='[')||(s.startsWith('(1 + 1/2 + 1/3 −')&&depth===0)||
        (s.startsWith('SSB = 5[')&&x==='[')||(s.startsWith('MPS = [(')&&x==='(')||
        (s.startsWith('NI − (')&&depth===0))){
      const lines=[''];
      for(const t of a){
       if(t.kind==='add'&&lines.at(-1)&&(!s.startsWith('(1 + 1/2')||t.x==='−'))lines.push('');
       lines[lines.length-1]+=t.v;
      }
      if(lines.length>1)inner=stacked(lines);
     }
     const rows=a.filter(t=>t.x==='[');
     if(closed&&x==='['&&rows.length&&a.every(t=>t.x==='['||t.x===',')){
      inner=attr('mtable',rows.map(t=>attr('mtr',t.cells.map(c=>attr('mtd',row(c))).join(''))).join(''));
     }
     const cells=[''];
     for(const t of a)if(t.x===',')cells.push('');else cells[cells.length-1]+=t.v;
     v=row(mo(x)+inner+(closed?mo(close):''));
     items.push({x,v,inner,cells});continue;
    }
    if((x==='′'||x==='″')&&items.length){
     let n=x==='″'?2:1;
     while(ts[i]==='′'){n++;i++}
     const base=items.at(-1);
     base.v=attr('msup',base.v+mo(n===2?'″':'′'.repeat(n)));
     continue;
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
    else if(/^(rank|adj|det|Bin|Pois|Geo|HG|Mult|lim)$/.test(x))v='<mo form="prefix" lspace="0em" rspace="0.14em">'+x+'</mo>';
    else v=atom(x==='*'?'×':x==='~'?'∼':x);

    if(/^[A-Za-z]{2,}$/.test(x)&&/^[A-Za-z]{2,}$/.test(items.at(-1)?.x||''))items.push({x:' ',v:'<mspace width="0.25em"/>'});
    items.push({x,v,kind});
   }
   for(let n=items.length-2;n>=0;n--){
    const a=items[n],b=items[n+1];
    if(a.x==='C'&&b.x==='('&&b.cells.length===2&&!b.plain){
     a.v=row(mo('(')+'<mfrac linethickness="0">'+b.cells.map(row).join('')+'</mfrac>'+mo(')'));items.splice(n+1,1);
    }else if(a.x==='lim'&&b.x==='('&&b.inner.includes('→')){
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
    // Ratios of sums have a complete summation on each side of the bar.
    if(items[l-1]?.x==='∑'&&items[r]?.x==='∑')l--;
    if(items[r]?.kind==='add')r++;
    if(items[r]?.kind==='big')r++;
    while(!stop(items[r])){
     if(r>n+1&&/^(dx|dt|du|dy|dq|dz|dk|dθ|dP|dQ|share)$/.test(items[r].x))break;
     r++;
    }
    if(l===n||r===n+1){items[n].v=mo('÷');continue}
    let numerator=join(items.slice(l,n));
    const denominator=join(items.slice(n+1,r));
    if(/^(NAV|BV_common) = /.test(s)&&items[l].inner){
     const split=items[l].inner.split(mo('−'));
     if(split.length===2){
      const parts=split[1].split('<mspace width="0.18em"/>');
      const rest=parts.length<3?[mo('−')+split[1]]:[mo('−')+parts.slice(0,2).join('<mspace width="0.18em"/>'),parts.slice(2).join('<mspace width="0.18em"/>')];
      numerator=stacked([split[0],...rest]);
     }
    }
    items.splice(l,r-l,{x:'frac',v:frac(numerator,denominator)});n=l;
   }
   return items;
  }
  function join(a){return a.map(t=>t.v).join('')}
  const a=group('',0),chunks=[''];
  for(let k=0;k<a.length;k++){
   const t=a[k],p=a[k-1];
   if(t.x==='['&&p?.x==='['&&s.startsWith('Cov(A, B) ='))chunks.push('');
   if(k&&k<a.length-1&&(t.kind==='cmp'||t.kind==='add'&&!['cmp','add','mul','big'].includes(p?.kind)||t.kind==='mul'&&s.length>35)){
    if(s.startsWith('Chebyshev:')&&t.kind==='add') {chunks[chunks.length-1]+=t.v;continue}
    if(t.x===','||t.x==='،'||t.x===':'){chunks[chunks.length-1]+=t.v;chunks.push('');continue}
    chunks.push('');
   }
   chunks[chunks.length-1]+=t.v;
  }
  return chunks.filter(Boolean).map(c=>'<math dir="ltr" xmlns="http://www.w3.org/1998/Math/MathML">'+row(c)+'</math>').join('');
 }
 function formula(s){
  const v=String(s).trim();
  if(!v)return '';
  if(/^[\/÷]|[\/÷−-]$/.test(v))return '<bdi dir="ltr">'+esc(s)+'</bdi>';
  const cond=v.match(/^(.+?)\s{2,}(\(ρ = −1\))$/);
  if(cond)return formula(cond[1])+' '+formula(cond[2]);
  const depth=[...v].reduce((n,c)=>n+(c==='('?1:c===')'?-1:0),0);
  if(/^[=×]|[=+]$/.test(v)||depth){
   if(/^\([^()]+,\s*[^()]+\]$/.test(v))return '<bdi dir="ltr">'+esc(v)+'</bdi>';
   const m=v.match(/^([=×]\s*|\)\s*)|(\s*[=+×(])$/);
   if(m){
    const rest=v.slice(m[1]?m[0].length:0,m[1]?undefined:-m[0].length);
    return m[1]?esc(m[0])+(rest?formula(rest):''):(rest?formula(rest):'')+esc(m[0]);
   }
   if(depth<0&&v.endsWith(')'))return formula(v.slice(0,-1))+')';
   if(depth>0&&v.startsWith('('))return '('+formula(v.slice(1));
   return '<bdi dir="ltr">'+esc(v)+'</bdi>';
  }
  return '<span class="tm" dir="ltr" data-expr="'+esc(s)+'">'+compile(s)+'</span>';}
 const scientific=/[=×÷^_√∛∜∫≥≤Σ∑∏≠±≈∞⇒⇔→∂∇∈∪∩²³¹⁰₀-ₜ⁴-⁹ᵃ-ᵿα-ωΔΩΛ]|[0-9۰-۹A-Za-z)]\s*[+−]\s*[\dA-Za-z(۰-۹]|\[\[|\b(?:lim|ln|log|exp|sin|cos|tan|det|Var|Cov|sqrt)\b|[A-Za-z]\([^)]+\)|\d!|\d%/u;
 function isMath(s){
  if(s.startsWith('/')||s.endsWith('/'))return false;
  if(/^(?:\(CA\s*[-−]\s*Inv\)\s*\/\s*CL|Cov\(Ri,Rm\)\/Var\(Rm\))$/.test(s))return true;
  if(/[ᵀⁿ∏Π]|[A-Za-z]\*(?=[ ,)=]|$)/.test(s))return true;
  if(/\b(?:rank|det|adj|Bin|Pois|Geo|Mult|HG|C)\s*\(|[A-Za-z)](?:′|″)+|[ˣʰʳʸ]/u.test(s))return true;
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
  if(/^[a-zA-Z0-9]+\s*-\s*(?:[0-9]+|[a-zA-Z])$/.test(s)||scientific.test(s)||/\d\s+-\s+\d/.test(s))return true;
  if(s.includes('/')&&!/^[a-zA-Z]{3,}\s*\/\s*[a-zA-Z]{3,}$/.test(s))return /[\d۰-۹A-Z()]|\b[a-z]\s*\/\s*[a-z]\b/.test(s)&&!/[a-z]{4,}\s*\/\s*[a-z]{4,}/.test(s);
  return /^(?:[a-zA-Z]|\d+)(?:\*|′|')$|^\[.+,.+\]$/.test(s);
 }
 // Isolate prose around unmarked equations. Keep exam IDs, English cloze blanks
 // and natural-language alternatives outside the mathematical grammar.
 const runs=/[\x20-\x7e۰-۹٫٪،Α-ω\u0300-\u036f\u1d00-\u1dff\u2070-\u209f\u2190-\u22ffˣʰʳʸ²³¹½¼¾×÷′″ŷȳ⌊⌋⌈⌉…±]+/gu;
 function prose(s,forced=false){
  if(/\bp\s*[-−]\s*value\b/i.test(s))return s.split(/(\bp\s*[-−]\s*value\b)/i).map((v,i)=>i%2?'<bdi dir="ltr" class="statLabel">p‑value</bdi>':prose(v,forced)).join('');
  if(!s)return '';
  const dates=/([0-9۰-۹]{4}\/[0-9۰-۹]{1,2}\/[0-9۰-۹]{1,2})/;
  if(dates.test(s))return s.split(dates).map((v,i)=>i%2?'<bdi dir="ltr">'+esc(v)+'</bdi>':prose(v,forced)).join('');
  if(/^(?:\(CA\s*[-−]\s*Inv\)\s*\/\s*CL|Cov\(Ri,Rm\)\/Var\(Rm\))$/.test(s.trim()))return formula(s.trim());
  // The two alternatives for degrees of freedom are notes, outside the fraction.
  if(forced&&s.includes('χ² = Σ(O−E)²/E  (df = k−1−m  یا  (r−1)(c−1))'))
   return prose(s.replace('χ² = Σ(O−E)²/E  (df = k−1−m  یا  (r−1)(c−1))','χ² = Σ(O−E)²/E • df = k−1−m یا (r−1)(c−1)'),true);
  // In RTL prose, treat a booklet year and question number as a single LTR label.
  if(!forced&&/[ء-غف-يپچژگکۀی]/.test(s)&&/(?:1[34]\d{2}|۱[۳۴][۰-۹]{2})-\d{1,3}(?!\d)|۱[۳۴][۰-۹]{2}-[۰-۹]{1,3}(?![۰-۹])/.test(s))
   return s.split(/((?:1[34]\d{2}|۱[۳۴][۰-۹]{2})-[0-9۰-۹]{1,3}(?![0-9۰-۹]))/).map((v,i)=>i%2?marked(v):prose(v)).join('');
  if(/V[₁₂₃]/.test(s)&&!/=[^=]/.test(s))return s.split(/(V[₁₂₃])/).map((v,i)=>i%2?formula(v):prose(v)).join('');
  if(!/[آ-ی]/.test(s)&&/[A-Za-z]+[₀-₉]/.test(s)&&/\b(?:that|should|would|have|could|to|be)\b/i.test(s))
   return s.split(/([A-Za-z]+[₀-₉]+)/).map((v,i)=>i%2?formula(v):esc(v)).join('');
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
  if(s.startsWith('مثلاً ۱۰٪ از ۲۲۰ پس از کسر خودش = ')){
   const i=s.indexOf('=');
   return esc(s.slice(0,i))+'= '+formula(s.slice(i+1).trim());
  }
  // Separate prose at script boundaries before the arithmetic grammar sees a slash.
  if(/^(?:اگر با جایگذاری|مثلاً در پواسون|۸۰٪ اثربخشی چون|اگر نشت نقد|دقیقاً برابر P|و کنترل از نسبت|روش جایگزین با عامل)/.test(s))
   return prose(s.replace(/!$/,''))+(s.endsWith('!')?'!':'');
  if(/^(?:NI|NNP|GNP|MV|PI) [−-] [(]?[آ-ی]/.test(s))return formula(s);
  if(/[ء-غف-يپچژگکۀی]/.test(s)&&/[=×]/.test(s)&&!/[؛؟_]/.test(s)&&s.length<130&&!s.includes('روشنی/'))return formula(s);
  if(/^(?:\d{4}-\d{1,3}|[۰-۹]{4}-[۰-۹]{1,3})$/.test(s))return '<bdi dir="ltr" class="examRef">'+esc(s)+'</bdi>';
  if(/^p\s*[-−]\s*value$/i.test(s))return prose(s);
  if(/^[a-zA-Z]$|^V[₁₂₃]$|^[۰-۹0-9]+(?:[.٫][۰-۹0-9]+)?$/.test(s))return formula(s);
  if(/^هارمونیک ≤ هندسی ≤ حسابی$/.test(s))return '<bdi class="orderNames" dir="ltr">'+s.split(' ≤ ').map(a=>'<bdi dir="rtl">'+esc(a)+'</bdi>').join(' ≤ ')+'</bdi>';
  if(/[₀-₉]/.test(s)&&/\b(?:that|should|would|have|could|to|be)\b/i.test(s))return '<bdi dir="ltr">'+prose(s)+'</bdi>';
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
  s=String(s).replaceAll('बराबर','برابر')
   .replace(/([A-Za-z])'(?=[A-Za-z])/g,'$1’').replace(/([A-Za-z)\]])'+/g,m=>m[0]+'′'.repeat(m.length-1)).replaceAll("'","’");
  if(solution)s=s.replace(/([a-zA-Z])(?=ها(?:ی|[،. ]|$))/g,'$1 ');
  if(!solution&&/[آ-ی]/.test(s)){
   // Match letters, never the decimal separator or percent sign inside Arabic runs.
   s=s.replace(/([ء-غف-يپچژگکۀی])(?=[a-zA-Z0-9۰-۹])|([a-zA-Z0-9۰-۹])(?=[ء-غف-يپچژگکۀی])/gu,'$1$2 ')
      .replace(/\x60,(?=\s|$)/g,'`،');
  }
  // Keep code tokens atomic, including stars used as optimality indices.
  if(!solution)s=s.replace(/(?<!\*)\*(?!\*)«([^»]+)»\*/g,'«$1»').replace(/^(\(Paragraph \d+\))\*/, '$1');
  const re=solution?/~([^~]+)~/g:/`([^`]+)`|\*\*(.+?)\*\*|(?<![\w*])\*(?![\s*])([^*]+?)(?<!\s)\*(?![\w*])/g;
  let out='',prev=0;
  const plain=x=>prose(solution?x:x.replaceAll('`','').replace(/\*\*/g,'').replace(/(?<![A-Za-z0-9Α-ω])\*/g,''));
  for(const m of s.matchAll(re)){
   const token=m[1],before=s[m.index-1]||'',after=s[m.index+m[0].length]||'';
   out+=plain(s.slice(prev,m.index));
   if(token&&/[آ-ی]/.test(before)&&/^[a-zA-Z0-9۰-۹]/.test(token))out+=' ';
   if(m[2])out+='<strong>'+inline(m[2])+'</strong>';
   else if(m[3])out+=/^[a-zA-Z& ]{1,20}$/.test(m[3])?'<em dir="ltr" class="termLabel">'+esc(m[3])+'</em>':'<em>'+inline(m[3])+'</em>';
   else {
    const body=token.includes('**')?inline(token):marked(token.replace(/(?<![A-Za-z0-9Α-ω])\*/g,''));
    // Atomic inline-flex boxes otherwise allow a comma to start the next line.
    if(!solution&&body.startsWith('<span class="tm"')&&/[،؛؟.!:]/.test(after)&&/[ء-غف-يپچژگکۀی]/.test(s)){
     out+='<span class="mathWithStop" dir="rtl"><span>'+body+'</span><span>'+after+'</span></span>';
     prev=m.index+m[0].length+1;continue;
    }
    out+=body;
   }
   if(token&&/[آ-ی]/.test(after)&&/[a-zA-Z0-9۰-۹)]$/.test(token))out+=' ';
   prev=m.index+m[0].length;
  }
  return out+plain(s.slice(prev));
 }
 return {inline,prose,formula,marked};
})();
// Natural wrapping happens only between top-level terms. Scale individual
// indivisible terms (e.g. matrices) only if wider than their container.
if(typeof ResizeObserver!=='undefined'){
 const resizing=new Map();
 const fit=box=>{
  if(!box.isConnected||!box.clientWidth||box.closest('.lens'))return;
  const max=box.getBoundingClientRect().width;
  for(const m of box.querySelectorAll("math")){
   const normal=Math.max(m.scrollWidth,m.getBoundingClientRect().width/(parseFloat(m.style.zoom)||1));
   if(normal<=max+.5&&!m.style.zoom)continue;
   const z=normal<=max+.5?1:Math.max(.78,(max-1)/Math.max(1,normal));
   if(Math.abs(z-(parseFloat(m.style.zoom)||1))>.004)resizing.set(m,z.toFixed(4));
  }
 };
 const nodes=new Set();
 const flush=()=>{for(const [m,z] of resizing){
  const parent=m.parentElement;
  if(!parent)continue;
  m.closest('.tm').classList.add('fitted');
  m.style.zoom=z;
  // Keep a long, indivisible fraction readable. Scroll only that term.
  if(Number(z)<=.78 && !parent.classList.contains('mathPan')){
   const pan=document.createElement('span');
   pan.className='mathPan';pan.tabIndex=0;
   m.before(pan);pan.append(m);
  }else if(Number(z)>.78&&parent.classList.contains('mathPan'))parent.replaceWith(m);
 }resizing.clear()};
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
