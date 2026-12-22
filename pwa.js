'use strict';
if(window.isSecureContext&&/^https?:$/.test(location.protocol)&&'serviceWorker' in navigator){
 const sw=navigator.serviceWorker,info=document.getElementById('offlineInfo'),notice=document.getElementById('releaseNotice');
 let registration,waiting=false,pending=false,requested=false;
 function inExam(){
  if(u.exam)return true;
  try{return !!JSON.parse(localStorage.getItem(key))?.exam}catch{return false}
 }
 let stall;
 function watchInstall(){
  clearTimeout(stall);
  if(info.dataset.ready)return;
  stall=setTimeout(()=>{
   info.textContent='آماده‌سازی متوقف شده است. اتصال و فضای آزاد را بررسی کن.';
   retry();
  },110000);
 }
 function retry(){
  const b=document.createElement('button');b.className='link';b.textContent='تلاش دوباره';
  b.onclick=()=>{if(inExam())return toast('پس از پایان آزمون دوباره تلاش کن.');if(sw.controller){info.textContent='تلاش دوباره برای آماده‌سازی آفلاین';watchInstall();poll()}else location.reload()};
  info.append(' ',b);
 }
 function displayNotice(){notice.hidden=!(waiting||pending)}
 function checkWorker(){
  if(registration?.waiting&&sw.controller){waiting=true;displayNotice()}
 }
 function poll(){sw.controller?.postMessage({type:'taraz-check'})}
 sw.addEventListener('message',({data})=>{
  if(data?.type==='taraz-reload'&&requested){requested=false;if(!inExam())location.reload();return}
  if(data?.type!=='taraz-status')return;
  if(data.progress){
   if(!info.dataset.ready){
    watchInstall();
    info.textContent='در حال آماده‌سازی آفلاین · '+fa(data.progress)+' از '+fa(data.total)+' فایل';
   }
   return;
  }
  clearTimeout(stall);
  pending=!!data.pending;displayNotice();
  info.textContent=data.active?'آمادهٔ استفادهٔ آفلاین · '+fa((data.size/1000000).toFixed(1))+' مگابایت · '+data.active:'دانلود آفلاین کامل نشد. پس از اتصال دوباره صفحه را باز کن.';
  info.dataset.ready=data.active||'';if(!data.active)retry();
 });
 document.getElementById('applyRelease').onclick=()=>{
  if(inExam()){toast('پس از پایان آزمون به‌روزرسانی کن.');return}
  if(!confirm('صفحه دوباره بارگذاری می‌شود. نسخهٔ جدید را اجرا می‌کنی؟'))return;
  if(inExam())return;
  requested=true;
  if(registration?.waiting)registration.waiting.postMessage({type:'taraz-activate-worker'});
  else sw.controller?.postMessage({type:'taraz-accept'});
 };
 sw.addEventListener('controllerchange',()=>{
  waiting=false;displayNotice();
  if(requested&&!inExam())sw.controller?.postMessage({type:'taraz-accept'});else poll();
 });
 window.addEventListener('online',poll);
 // Check the same-origin version list on long sessions, outside timed work.
 setInterval(()=>{if(!document.hidden&&!inExam()&&navigator.onLine)poll()},3600000);
 async function boot(){
  watchInstall();
  info.textContent='در حال آماده‌سازی آفلاین · تا پایان دریافت، اتصال را حفظ کن.';
  try{
   // Reuse the already parsed bank on first install. Its frozen serializer
   // writes numeric year keys in descending order, unlike JSON.stringify.
   // The worker checks every byte against the release hash before caching.
   if(!sw.controller&&'caches' in window){
    try{
     const src=Object.keys(SRC).sort((a,b)=>b-a).map(k=>JSON.stringify(k)+':'+JSON.stringify(SRC[k])).join(',');
     const text='const {Q,L,SRC,NOTES}={"Q":'+JSON.stringify(Q)+',"L":'+JSON.stringify(L)+',"SRC":{'+src+'},"NOTES":'+JSON.stringify(NOTES)+'};\n';
     const base=new URL('./',location.href).href;
     const stage=await caches.open('taraz:'+base+':bootstrap');
     await stage.put(base+'bank.js',new Response(text,{headers:{'Content-Type':'text/javascript; charset=utf-8'}}));
    }catch{} // Storage restricted: worker downloads normally.
   }
   registration=await sw.register('./sw.js',{scope:'./',updateViaCache:'none'});
   // A controllerchange can occur before register() settles or be missed
   // on a restored page. Request the cached status independently of network.
   sw.ready.then(reg=>reg.active?.postMessage({type:'taraz-status-request'}));
   const observe=()=>{
    const installing=registration.installing;
    installing?.addEventListener('statechange',()=>{
     if(installing.state==='redundant'&&!sw.controller)info.textContent='دانلود آفلاین کامل نشد. اتصال و فضای آزاد را بررسی کن و صفحه را دوباره باز کن.';
     if(installing.state==='redundant'&&!sw.controller){clearTimeout(stall);retry()}
     checkWorker();
    });
   };
   observe();registration.addEventListener('updatefound',observe);
   checkWorker();poll();
  }catch{clearTimeout(stall);info.textContent='ذخیرهٔ آفلاین در این مرورگر در دسترس نیست.';retry()}
  }
 if(document.readyState==='complete')boot();else window.addEventListener('load',boot,{once:true});
 window.addEventListener('pageshow',e=>{if(e.persisted)poll()});
}
