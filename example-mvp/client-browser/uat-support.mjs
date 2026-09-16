import assert from 'node:assert/strict';
export function helpers(page,records){
 async function reply(method,fn){
  const response=page.waitForResponse(r=>r.url().endsWith('/api/'+method)&&r.request().method()==='POST');
  await fn();const result=await (await response).json();records.push({method,result});assert.equal(result.ok,true,JSON.stringify(result));
  await page.waitForLoadState('networkidle');
  return result;
 }
 async function observe(){
  return page.evaluate(async()=>{const r=await fetch('/api/Observe',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({instance:'a'})});return r.json();});
 }
 async function step(n=1){return reply('Step',()=>page.locator(`[data-step="${n}"]`).click());}
 async function action(id){await reply('SubmitAction',()=>page.locator('#'+id).click());await step();return actor();}
 async function actor(id='human'){return (await observe()).data.actors.find(a=>a.actor_id===id);}
 async function key(name){await page.locator('#viewport').focus();await reply('SubmitAction',()=>page.keyboard.press(name));await step();return actor();}
 return {reply,observe,step,action,actor,key};
}
