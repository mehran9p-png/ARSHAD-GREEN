'use strict';
globalThis.TarazStudy=(()=>{
 const intervals=[1,5,14,30];
 const valid=(ok,message='دادهٔ نامعتبر')=>{if(!ok)throw Error(message)};
 function normalize(t){
  return String(t??'').normalize('NFKC').toLowerCase().replace(/[۰-۹]/g,c=>c.charCodeAt(0)-1776).replace(/[٠-٩]/g,c=>c.charCodeAt(0)-1632)
   .replace(/[\u064B-\u065F\u0670\u200b-\u200f\u202a-\u202e\u2066-\u2069ـ]/g,'').replace(/\s+/g,'')
   .replace(/[آأإٱ]/g,'ا').replace(/ؤ/g,'و').replace(/[يىئ]/g,'ی').replace(/ك/g,'ک').replace(/[ۀة]/g,'ه')
   .replace(/مس[ءیا]?له/g,'مساله');
 }
 function matches(q,text,cache,id){
  const fields=cache?.get(id)??[q.year,q.number,q.code,q.subject,q.chapter,q.topic,q.keywords].flat().map(normalize);
  cache?.set(id,fields);
  return text.replace(/م[ـ\s\u064B-\u065F\u200c]*س[ـ\s\u064B-\u065F\u200c]*[ئإأءیيىا]?[ـ\s\u064B-\u065F\u200c]*ل[ـ\s\u064B-\u065F\u200c]*[هةۀ]/gu,'مساله').trim().split(/\s+/).map(normalize).every(t=>fields.some(f=>/^\d+$/.test(t)?f===t:f.includes(t)));
 }
 function nextReview(today,stage=-1,passed=false){
  valid(Number.isInteger(stage)&&stage>=-1&&stage<intervals.length);
  const i=passed?stage+1:0;
  if(i===intervals.length)return null;
  const date=new Date(today+'T00:00:00Z');valid(date.toISOString().slice(0,10)===today);
  date.setUTCDate(date.getUTCDate()+intervals[i]);
  return {stage:i,due:date.toISOString().slice(0,10)};
 }
 function studyPlan(topics,subjects,days,goal){
  valid(Number.isSafeInteger(days)&&days>0&&Number.isSafeInteger(goal)&&goal>0);
  const priority=topics.map(t=>{
   const s=subjects.find(s=>s.title===t.subject);valid(s?.weight>0&&t.count>0);
   return {...t,score:s.weight*t.count*(t.factor??(1-(t.accuracy??0.5)))};
  }).sort((a,b)=>b.score-a.score);
  const sum=priority.reduce((a,t)=>a+t.score,0);
  let carry=0;
  return priority.map(t=>{
   const portion=sum?days*goal*t.score/sum:0;
   const suggested=Math.round(portion+carry)-Math.round(carry);
   carry+=portion;return {...t,suggested};
  });
 }
 function secondsLeft(deadline,now=Date.now()){
  valid(Number.isSafeInteger(deadline)&&Number.isSafeInteger(now));
  return Math.max(0,Math.ceil((deadline-now)/1000));
 }
 return {normalize,matches,nextReview,studyPlan,secondsLeft};
})();

// FSRS-4.5, open-spaced-repetition default weights. One review step per
// calendar day, target retention .90. No fuzz, no intra-day learning steps.
function fsrsStep(prev,grade,day){
 if(!Number.isInteger(grade)||grade<1||grade>4)throw Error('درجهٔ یادآوری نامعتبر است');
 const w=[0.4,0.6,2.4,5.8,4.93,0.94,0.86,0.01,1.49,0.14,0.94,2.18,0.05,0.34,1.26,0.29,2.61];
 const clamp=(x,a,b)=>Math.min(b,Math.max(a,x));
 let s=w[grade-1],d=clamp(w[4]-(grade-3)*w[5],1,10),elapsed=0;
 if(prev){
  elapsed=Math.max(0,(Date.parse(day)-Date.parse(prev.last))/86400000);
  const R=Math.pow(1+19/81*elapsed/prev.s,-.5);
  d=clamp(w[7]*w[4]+(1-w[7])*(prev.d-w[6]*(grade-3)),1,10);
  if(grade===1){
   s=Math.min(prev.s,w[11]*prev.d**(-w[12])*((prev.s+1)**w[13]-1)*Math.exp(w[14]*(1-R)));
  }else{
   const hard=grade===2?w[15]:1,easy=grade===4?w[16]:1;
   s=prev.s*(1+Math.exp(w[8])*(11-prev.d)*prev.s**(-w[9])*Math.expm1(w[10]*(1-R))*hard*easy);
  }
 }
 s=clamp(s,.1,36500);
 const interval=grade===1?1:clamp(Math.round(s),1,36500);
 const due=new Date(Date.parse(day)+interval*86400000).toISOString().slice(0,10);
 return {s,d,last:day,grade,interval,due,reps:(prev?.reps||0)+1};
}
function adaptiveReview(item,rating,day=today()){
 const level=item?.stage??item?.level??-1;
 // Old exports have no observations of stability. Anchor their first step
 // to the former interval and keep the original due date until rated.
 let prev=item?.fsrs;
 if(!prev&&level>=0){
  const s=[1,5,14,30][level],due=item.due??new Date(item.date).toLocaleDateString('sv-SE');
  prev={s,d:4.93,last:new Date(Date.parse(due)-s*86400000).toISOString().slice(0,10)};
 }
 const fsrs=fsrsStep(prev,rating,day);
 return {stage:rating<=2?0:Math.min(3,level+1),due:fsrs.due,fsrs};
}
function flashRecord(previous,rating){
 const next=adaptiveReview(previous,rating);
 return {date:calendarStart(next.fsrs.interval),level:next.stage,fsrs:next.fsrs};
}
