export function pixels(canvas,{layer,label,palette,size}){
 canvas.width=size;canvas.height=size;
 const selector=document.querySelector('#layer');selector.value=layer;
 selector.dispatchEvent(new Event('change'));
 const c=canvas.getContext('2d'),w=canvas.width,m=w*.05,u=(w-3*m)/32;
 const checks=[];
 function at(x,z,color,part=.5){
  const p=[Math.floor(m+(x+16+part)*u),Math.floor(m+(z+16+.5)*u)];
  const rgba=[...c.getImageData(...p,1,1).data];
  const expected=[...color.matchAll(/[a-f\d]{2}/gi)].map(v=>parseInt(v[0],16));
  if(rgba.slice(0,3).join()!==expected.join())throw Error(`PIXEL_MISMATCH ${layer} ${x},${z} ${rgba} ${color}`);
  checks.push({cell:[x,z],pixel:p,rgba,color});
 }
 at(2,-13,palette.human_r,.25);at(2,-13,palette.witch_r,.75);
 at(12,0,'#727b83');at(-10,-15,'#e3e3dc');
 const xs=layer==='visited'?(label==='initial'?[-5]:[-5,-4,-3,-2]):
  label==='dead'?[]:[label==='initial'?-5:-2];
 for(const x of xs)at(x,-13,palette.witch_r);
 if(layer!=='visited'||label==='initial')at(-4,-13,'#e3e3dc');
 if(label==='dead'&&layer!=='visited')at(-2,-13,'#727b83');
 return {checks,width:w,height:canvas.height,tick:Number(canvas.dataset.tick),
  snapshot_id:canvas.dataset.snapshotId,score_text:document.querySelector('#scores').textContent,
  png:canvas.toDataURL('image/png')};
}
