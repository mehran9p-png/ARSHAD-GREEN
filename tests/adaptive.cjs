// Deterministic boundary tests for study planning, weekly evidence and exam scores.
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
process.chdir(__dirname+'/..');
const ctx=vm.createContext({console,check:assert,document:{querySelector(){return{}}},window:{},localStorage:{getItem(){return null}},setInterval(){}});
for(const name of ['math','config','bank','lib/progress','lib/study','lib/timing','lib/coach','features','lessons','experience','path','mock','studio','app']){
 let s=fs.readFileSync(name+'.js','utf8');
 if(name==='app')s=s.slice(0,s.indexOf('const views='));
 vm.runInContext(s,ctx,{filename:name});
}
vm.runInContext(`
const eq=(a,b)=>check.equal(JSON.stringify(a),JSON.stringify(b));
const prior={s:4,d:5,last:'2027-01-01',reps:1};
const results=[1,2,3,4].map(g=>fsrsStep(prior,g,'2027-01-05'));
eq(results.map(t=>t.interval),[1,10,14,23]);
eq(results.map(t=>+t.d.toFixed(4)),[8.3418,6.666,4.9902,3.3145]);
eq(results.map(t=>+t.s.toFixed(5)),[0.83471,10.17263,14.26377,23.22301]);
eq(fsrsStep(null,4,'2028-02-22').due,'2028-03-01');
check.throws(()=>fsrsStep(null,5,today()));
check.ok(fsrsStep(prior,3,'2027-01-10').s>results[2].s);
// Published py-fsrs tests/test_basic.py, 2022-11-29
let previous=null,stamp=Date.parse('2022-11-29');
[0,0,1,3,8,21].forEach((delta,i)=>{
 stamp+=delta*86400000;previous=fsrsStep(previous,i?3:1,new Date(stamp).toISOString().slice(0,10));
});
check.ok(Math.abs(previous.s-53.62691)<.0001&&Math.abs(previous.d-6.3574867)<.0001);
const tomorrow=new Date(calendarStart(1)).toLocaleDateString('sv-SE');
const id0=Q[0].id;
saveAnswer(Q[0],answer(Q[0]),'guess');
saveAnswer(Q[1],answer(Q[1])%4+1);
eq(u.reviews[id0].due,tomorrow);
eq(u.reviews[Q[1].id].fsrs.grade,1);
enrollTips();enrollTips();
eq(agenda().length,55);eq(new Set(agenda().map(x=>x.id)).size,55);
check.ok([...tips.keys()].every(i=>u.recalls[i]&&pathItem(i)));
console.log('PASS FSRS-6 vector four grades, leap day, delay, wrong/guess and 53 stable key points in one queue');
u=restoreData({});
u.goal=80;
u.weekMinutes=[0,30,60,30,15,0,45];
eq(horizon(7),60);eq(horizon(21),180);eq(weekGoal(),60);
for(let n=0;n<32;n++){
 const sum=Array.from({length:n},(_,i)=>Math.floor(budgetMinutes(i)/3)).reduce((x,y)=>x+y,0);
 eq(horizon(n),sum);
}
u.weekMinutes[dayIndex()]=0;
eq(pathList(),[]);eq(dailyLimit(),0);eq(getPlan(1).reduce((x,t)=>x+t.suggested,0),0);
u.weekMinutes[dayIndex()]=18;
eq(pathList().length,6);check.ok(readings.has(pathList()[0]));
eq(readings.size,49);
for(const q of Q.slice(0,9))u.reviews[q.id]={due:today(),stage:0};
eq(pathList().length,6);eq(dueIDs().length,9);check.ok(overflowHint(9).includes('۳ مرور'));
console.log('PASS weekly calendar, 32 horizons, zero-day and saturation; 9 due -> 6 slots, 3 still queued');
u=restoreData({});
for(let i=0;i<50;i++){
 const e=mockPaper(0,'s'+i);
 eq(mockPaper(0,'s'+i).ids,e.ids);
 eq(e.repeatsBySubject,Array(8).fill(0));
 eq(mockParts(e).map(g=>g.ids.length),composition);
 check.ok(e.ids.every(id=>!Object.hasOwn(NOTES,id)));
 eq(new Set(e.ids).size,150);
 for(const g of mockParts(e)){
  const valid=Q.filter(q=>q.s===g.s&&!Object.hasOwn(NOTES,q.id));
  for(const unit of new Set(valid.map(q=>q.lessonId))){
   const ideal=valid.filter(q=>q.lessonId===unit).length/valid.length*g.ids.length;
   const actual=g.ids.filter(id=>byId[id].lessonId===unit).length;
   check.ok(Math.abs(actual-ideal)<1.00000001);
  }
 }
}
const t=Date.now(),p1=mockPaper(0,'۱۴۰۵'),p2=mockPaper(0,'1406');
check.notEqual(p1.ids.join(),p2.ids.join());
eq(p1.seed,'1405');
const finished={...p1,id:String(t),end:t+9000000,finished:t+3000,ans:{},flags:{},i:0,confidence:{},helpers:false};
u.history=[finished];
const copy=mockPaper(0,'1405');
eq(copy.ids,p1.ids);eq(copy.repeatsBySubject,composition);eq(copy.repeats,150);
const persisted=JSON.parse(JSON.stringify(u));
eq(restoreData(persisted,true).history[0].ids,p1.ids);
check.throws(()=>restoreData({...persisted,history:[{...finished,seed:'<b>'}]},true));
check.throws(()=>restoreData({...persisted,weekMinutes:[-1,2]},true));
check.ok(timingView(finished).includes('ثبت نشده'));
console.log('PASS 50 seeded exam pairs, 49 proportional quotas per paper, exact stored replay and 8 repeat counts, missing timing');
u=restoreData({});check.equal(coachEvidence().n,undefined);
u.attempts={};
Q.forEach((q,i)=>{const v=answer(q);u.attempts['p'+(t-i)+'_t']=[q.id,v,t-(i%5)*86400000-i];u.ans[q.id]=v});
const band=coachEvidence();
eq(band.n,1720);
eq(band.high,100);eq(band.rows.length,8);check.ok(!('hi' in band)&&!('lo' in band));
check.ok(band.low<100&&band.low>80&&band.rows.every(g=>g.forecast.low>80&&g.forecast.high===100));
const expected=band.rows.reduce((s,g,i)=>s+coef[i]*g.forecast.low,0)/24;
eq(expected,band.low);
console.log('PASS sparse suppression and full coach bounds on synthetic 1720/1720:',band.low,band.high);
`,ctx);
