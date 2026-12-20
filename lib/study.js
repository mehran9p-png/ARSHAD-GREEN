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
