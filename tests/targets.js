()=>{
 const b=[...document.querySelectorAll('button')].filter(x=>x.offsetWidth&&x.checkVisibility()),box=e=>{const {left,right,top,bottom}=e.getBoundingClientRect();let a={left,right,top,bottom};for(let t=e.parentElement;t&&t!==document.body;t=t.parentElement){let c=getComputedStyle(t);if(c.overflowX!=='visible'||c.overflowY!=='visible'){const k=t.getBoundingClientRect();if(c.overflowX!=='visible'){a.left=Math.max(a.left,k.left);a.right=Math.min(a.right,k.right)}if(c.overflowY!=='visible'){a.top=Math.max(a.top,k.top);a.bottom=Math.min(a.bottom,k.bottom)}}}return a},small=b.filter(x=>x.offsetHeight<40||x.offsetWidth<40),hits=[];
 const rects=new Map(b.map(a=>[a,box(a)]));for(const [i,a] of b.entries()){
 let z=rects.get(a);
 for(const c of b.slice(i+1)){
 if(a.closest('nav')!==c.closest('nav')&&(a.closest('nav')||c.closest('nav')))continue;
 let v=rects.get(c);
 if(Math.min(z.right,v.right)-Math.max(z.left,v.left)>1&&Math.min(z.bottom,v.bottom)-Math.max(z.top,v.top)>1)hits.push(a.className+' '+a.textContent.slice(0,14)+' x '+c.className+' '+c.textContent.slice(0,14))
 }}
 return {n:b.length,s:small.length,types:[...new Set(small.map(b=>b.className+' '+b.offsetWidth+'x'+b.offsetHeight))],over:document.documentElement.scrollWidth-innerWidth,hits:[...new Set(hits)]}
 }