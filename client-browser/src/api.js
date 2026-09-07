export const state={snapshot:null,lease:'',sequence:0};
export const el=id=>document.getElementById(id);
export async function rpc(method, params={}) {
  const response=await fetch('/api/'+method,{method:'POST',headers:{'Content-Type':'application/json'},
    body:JSON.stringify({instance:el('instance').value,...params})});
  const result=await response.json();
  el('result').textContent=JSON.stringify(result,null,2);
  if(!result.ok) throw Error(result.code);
  return result;
}
export async function action(kind,extra={}) {
  if(!state.snapshot) return;
  return rpc('SubmitAction',{expected_tick:state.snapshot.tick,
    episode_id:state.snapshot.episode_id,action:{actor_id:el('actor').value,
      lease:state.lease,sequence:++state.sequence,kind,...extra}});
}
