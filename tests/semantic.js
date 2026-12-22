()=> {
 const e=document.createElement('div'),arr=(el,s)=>[...el.querySelectorAll(s)];
 const out={scans:{},bad:[],thousands:[],pairs:0,frames:0,units:[],fa:[],prose:[],rho:[],ni:0,slashes:[],comb:[],prime:[],star:[],recap:0,map:[],bold:0,words:{},pe:0,passages:0,aliases:{},checks:[]};
 const steps={
 28:['100,000,000/40,000','(100,000,000−40,000,000)/40,000','0.75/200,000'],
 29:['√200,000'],30:['320,000/640'],35:['100,000/100','500,000/100'],
 37:['5,700/12,000','(56,000−40,000)/40,000','30,000/(500×0.75)','30,000/375'],
 40:['4,200/300'],42:['48,000/600','320,000/32'],
 43:['54,000,000/90,000','720,000,000/90,000','(600,000,000−80,000,000)/260,000']};
 const fraction=x=>[...x.children].map(c=>c.textContent).join('/');
 function scan(area,group,id){
  const boxes=arr(area,'.tm');
  const g=out.scans[group]??={sections:0,boxes:0,wrong:[],pairs:0,frames:0};
  g.sections++;g.boxes+=boxes.length;
  for(const m of boxes){
   const d=m.dataset.expr.trim();
   if(!d||!m.textContent.trim()||d.split('(').length!==d.split(')').length||/^[=×÷/]|[=+×÷/−-]$/.test(d))out.bad.push([group,id,d.slice(0,44)]);
   if(/^\s*\/|\/\s*$/.test(d))out.slashes.push([id,d]);
   const pairs=arr(m,'mtext+mtext').filter(t=>/[آ-ی]/.test(t.textContent)&&/[آ-ی]/.test(t.previousElementSibling.textContent)).length;
   if(pairs){
    g.pairs+=pairs;g.frames++;
    if(group==='unit'){out.pairs+=pairs;out.frames++;if(!out.units.includes(id))out.units.push(id)}
   }
   const tokens=arr(m,'mn').map(x=>x.textContent);
   if(/\/|√/.test(d)&&[...d.matchAll(/(?<![.\d])\d{1,3}(?:,\d{3})+(?!\d)(?:\.\d+)?/g)].some(t=>!tokens.includes(t[0])))g.wrong.push([id,d.slice(0,60)]);
  }
 }
 for(let i=0;i<49;i++){
  e.innerHTML=unit(i);const body=e.querySelector('.unitBody'),find=s=>arr(body,s);
  scan(body,'unit',i);
  const fr=find('mfrac').map(fraction),roots=find('msqrt').map(x=>'√'+x.textContent);
  for(const f of steps[i]||[])if(![...fr,...roots].includes(f))out.thousands.push([i,f]);
  for(const phrase of ({8:['حد چپ','حد راست'],30:['وصول از مشتری'],42:['تولید لازم'],15:['تنوع مهارت','هویت وظیفه','اهمیت وظیفه','توانایی','انگیزش','فرصت']})[i]||[]){
   if(!find('mtext[dir=rtl]').some(t=>t.textContent===phrase))out.fa.push(phrase)
  }
  if(i===15&&(!fr.includes('(تنوع مهارت+هویت وظیفه+اهمیت وظیفه)/3')||!find('.tm').some(t=>t.textContent==='عملکرد=f(توانایی×انگیزش×فرصت)')))out.fa.push('MPS/f');
  const prose={10:['λ/(λ−t)'],12:['70/6','70/30','7/3'],13:['24/30'],23:['1/0.15']};
  if(prose[i]&&(!prose[i].every(x=>fr.includes(x))||fr.some(x=>/می‌شد|واریانس جامعه|درنمایی|در نمایی|اثربخشی|نشت/.test(x))))out.prose.push(i);
  if(body.querySelector('.dispute'))out.checks.push('unit '+i);
  if(i===37){
   const call=find('.tm').find(m=>m.dataset.expr.includes('30,000 / 375'));
   if(!call||arr(call,'mfrac').map(fraction).slice(-2).join('|')!=='30,000/(500×0.75)|30,000/375')out.checks.push('P_call')
  }
  if(i===29&&!find('msqrt').some(t=>t.querySelector('mn')?.textContent==='200,000'&&t.textContent==='200,000'))out.checks.push('root');
  if(i===17&&!fr.includes('دارایی جاری/بدهی جاری'))out.checks.push('label');
  if(i===32){out.rho=fr.filter(x=>x.startsWith('σB/'));out.condition=find('.tm').some(t=>t.dataset.expr==='(ρ = −1)'&&!t.querySelector('mfrac'))}
  if(i===22)out.ni=find('.tm').filter(t=>t.textContent==='NI−(مالیات سود شرکت+سود انباشته+بیمه اجتماعی)+انتقالی‌ها').length;
  const lines=readings.get('read'+i)?.lines||(StudyGuides[i]||FinanceGuides[lessonNames[i]]||RiskGuides[lessonNames[i]])[5];
  const heads=lines.filter(x=>x.startsWith('#')).slice(0,3).map(x=>x.slice(1).replace(/^[۰-۹٫]+\s*•\s*/,'').trim());
  const nav=find('.orientation ol li').slice(0,3);
  const tmp=document.createElement('div');
  heads.forEach((v,k)=>{tmp.innerHTML=studyInline(v);if(tmp.textContent!==nav[k]?.textContent)out.map.push([i,k])});
  for(const t of lines)if(t.split('**').length%2===0&&cleanText(t).split('**').length===t.split('**').length-1)out.bold++;
  if(i===27){
   history.replaceState(null,'','#unit/27');render();
   out.pe=+(body.textContent.includes('Price-to-Earnings Ratio')&&body.textContent.includes('نسبت قیمت به سود هر سهم')&&document.querySelector('#step2')?.previousElementSibling?.textContent.includes('P/E'));
  }
  out.recap+=find('.takeaways li').filter(t=>!teaching.intro[i].includes(t.textContent)).length;
  if([26,28,29,30,31,33,34,36,37].includes(i))out.words[i]=body.querySelector('.extended').textContent.trim().split(/\s+/).length;
 }
 for(const q of Q){
  e.innerHTML=formatSolution(q.solution);scan(e,'solutions',q.id);
  const a=ankiText(q.solution);
  const pairs=arr(e,'mfrac[linethickness="0"]').map(f=>[...f.children].map(t=>t.textContent).join(','));
  let v=a,missing=0;
  for(const pair of pairs){if(!v.includes('C('+pair+')'))missing++;else v=v.replace('C('+pair+')','')}
  if(missing)out.comb.push([q.id,missing]);
  const primes=a.match(/به توان \([′″]+\)/g);
  if(primes)out.prime.push([q.id,primes.length]);
  if(/به توان \(\s*بهینه/.test(a))out.star.push(q.id);
  if(Object.hasOwn(NOTES,q.id)){e.innerHTML=disputeWarning(q);scan(e,'notes',q.id)}
 }
 for(const [id,t] of [['1398-52','C(6,2)'],['1405-47','y′'],['1405-228','Q ستاره']])if(!ankiText(byId[id].solution).includes(t))out.checks.push(id);
 for(const r of formulaIndex()){
  e.innerHTML=relationCard(r.pair,r.title);scan(e,'library',r.id);
  if(e.querySelector('.dispute')||Object.values(NOTES).some(t=>e.textContent.includes(t)))out.checks.push('reference note '+r.id)
 }
 for(const term of ['FV','ارزش آینده','DFL','درجهٔ اهرم مالی','امار','آمار','نسبت آنی'])out.aliases[term]=formulaIndex().filter(r=>r.key.includes(TarazStudy.normalize(term))).map(r=>[r.id,r.index]);
 const old=u;u=restoreData({});
 for(let i=0;i<16;i++){
  u.recalls={['rec46-'+i]:{due:today()}};
  e.innerHTML=session('review');
  if(e.querySelector('.memory')?.textContent.includes(i<12?'six cleared after the deadline':'Equity Theory'))out.passages++;
 }
 u=old;activeStep=null;
 return out
}