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
eq(coef,[2,2,3,2,3,4,4,4]);
eq(capacity(10,30,12,2,150),{available:98,short:52,low:32,high:82,demand:150});
eq(capacity(0,30,12,0,20).short,20);
u.goal=12;u.minutes=30;
eq(getPlan(10).reduce((n,g)=>n+g.suggested,0),100);
eq(designPath().length,10);
const dayAt=i=>new Date(calendarStart(i)).toLocaleDateString('sv-SE');
u.target=dayAt(1);
eq(workload().short,1759);eq(workload().short-workload().reading,1710);
check.ok(designPath().slice(1).every(id=>!!byId[id])&&readings.has(designPath()[0]));
u.target=dayAt(200);check.ok(designPath()[1].startsWith('rec'));
u.minutes=36;eq(dailyLimit(),12);
const tip=[...tips.keys()][0];
eq(new Set([...tips.values()].map(t=>t.unit)).size,49);
for(const t of tips.values())check.ok(t.back&&t.front&&!t.front.includes(t.back));
u.recalls={[tip]:{stage:0,due:today()}};
eq(designPath()[0],tip);
eq(memoryDelay(pathItem(tip),true),4);
for(const [i,n] of [4,18,43,86].entries()){
 u.recalls[tip].stage=i;eq(memoryDelay(pathItem(tip),true),n);
 eq(memoryDelay(pathItem(tip),false),[1,1,2,2][i]);
}
console.log('PASS budget 98 slots, deficit 52 [32,82], target pressure and review priority, 49 units, '+tips.size+' key points');
u.weeklyGoal=82;
u.days={[today()]:{[tip]:5,'1405-1':2},[dayAt(-1)]:{'1405-1':5},[dayAt(-2)]:{},[dayAt(-3)]:{'1405-2':5}};
eq(streakDays(),2);
const k=(new Date().getDay()+1)%7,w=weekData();
eq(w.n,2+Number(k>=1)+Number(k>=3));eq(w.qs,w.n-1);eq(w.distinct,1+Number(k>=3));eq(weekGoal(),82);
eq(badge({count:10,distinct:4}),'در مسیر');eq(badge({count:10,distinct:5}),'نیمهٔ راه');eq(badge({count:10,distinct:10}),'پوشش کامل');
const valid=Q.filter(q=>!Object.hasOwn(NOTES,q.id));
const en=valid.filter(q=>q.s===0);
u.seenQuestions=Object.fromEntries(en.slice(23).map(q=>[q.id,true]));
const simPaper=mockPaper(0);
eq(simPaper.repeats,2);eq(simPaper.t,150);eq(new Set(simPaper.ids).size,150);
check.ok(simPaper.ids.every(id=>!Object.hasOwn(NOTES,id)));
eq(mockParts(simPaper).map(g=>g.ids.length),[25,15,20,25,20,15,15,15]);
check.ok(en.slice(0,23).every(q=>simPaper.ids.includes(q.id)));
const grade=(offset,wrong)=>({...simPaper,finished:calendarStart(offset)+1000,ans:Object.fromEntries(simPaper.ids.map((id,i)=>[id,wrong(i)?answer(byId[id])%4+1:answer(byId[id])]))});
const perfect=grade(0,()=>false),half=grade(-1,i=>i%2===0),bad=grade(-2,()=>true);
eq(mockScore(perfect).value,100);
check.ok(Math.abs(mockScore(bad).value+100/3)<1e-9);
eq(readiness([perfect,half,{...bad,repeats:31}]),null);
eq(readiness([perfect,half,{...bad,finished:half.finished}]),null);
eq(readiness([perfect,half,{...bad,ans:{}}]),null);
const band=readiness([perfect,half,bad]);
check.ok(Math.abs(band.low+100/3)<1e-9);eq(band.high,100);eq(band.n,3);
console.log('PASS daily streak, Saturday boundary, coverage badges, exactly two forced repeats, scores -33.333 to 100 and 3-day evidence floor');
const now=Date.now();
u.exam={...simPaper,id:String(now),i:0,end:now+9000000,spent:{[simPaper.ids[0]]:181000},ans:{},flags:{},confidence:{},helpers:false};
const restored=restoreData(JSON.parse(JSON.stringify(u)),true);
check.deepEqual(JSON.parse(JSON.stringify(restored)),JSON.parse(JSON.stringify(u)));
for(const bad of [{minutes:0},{minutes:1441},{weeklyGoal:3501},{recalls:{'tip55-0':{due:today(),stage:0}}},{seenQuestions:{'1405-1':1}},{exam:{...u.exam,repeats:151}}])
 check.throws(()=>restoreData({...u,...bad},true));
const legacy=JSON.parse(JSON.stringify(u));legacy.version=2;
for(const k of ['minutes','weeklyGoal','seenQuestions','recalls','days'])delete legacy[k];
legacy.days={};legacy.recalls={'rec48-0':{stage:1,due:today()}};delete legacy.exam.repeats;delete legacy.exam.repeatsBySubject;delete legacy.exam.seed;
check.deepEqual(JSON.parse(JSON.stringify(restoreData(legacy,true))),{...legacy,version:3});
const base=restoreData({}),local={...base,minutes:96,seenQuestions:{'1405-1':true}},remote={...base,weeklyGoal:41,seenQuestions:{'1405-2':true}};
const merged=mergeProgress(base,local,remote);
eq(merged.minutes,96);eq(merged.weeklyGoal,41);eq(Object.keys(merged.seenQuestions).length,2);
console.log('PASS active v2 -> v3, v3 all fields, strict invalid data and independent changes in two tabs');
`,ctx);
