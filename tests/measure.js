async (id)=>{
 const library=id===-1;
 history.replaceState(null,'','#'+(library?'formulas':'unit/'+id));render();
 if(library){let n=0;while($('#moreEquations')&&n++<11)$('#moreEquations').click()}
 const host=library?$('#eqResults'):$('.unitBody');
 host.querySelectorAll('details').forEach(x=>x.open=true)
 await document.fonts.ready;
 await new Promise(ok=>requestAnimationFrame(()=>requestAnimationFrame(()=>requestAnimationFrame(ok))));
 const out={id,width:innerWidth,boxes:0,small:0,children:0,nodes:0,min:100,internal:[],samples:[],page:document.documentElement.scrollWidth-innerWidth}
 for(const box of host.querySelectorAll('.tm')){
  const visible=box.clientWidth&&!box.closest('.multi thead')&&box.checkVisibility();
  const desc=box.dataset.expr;
  if(visible&&(box.scrollWidth>box.clientWidth+1||[...box.querySelectorAll('.mathPan')].some(x=>x.scrollWidth>x.clientWidth+1)))out.internal.push([desc,box.clientWidth,box.scrollWidth]);
  for(const m of box.querySelectorAll('math')){
   let z=Number(m.style.zoom||1);out.boxes++;if(z<0.78)throw Error('zoom '+z);
   for(const e of [m,...m.querySelectorAll('*')]){
    if(e!==m)out.nodes++;
    let fs=parseFloat(getComputedStyle(e).fontSize)*z;
    out.min=Math.min(out.min,fs)
    if(fs<12){if(e===m)out.small++;else out.children++;if(out.samples.length<3)out.samples.push([desc.slice(0,49),e.localName,fs])}
   }
  }
 }
 return out
}