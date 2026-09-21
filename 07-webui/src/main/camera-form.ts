const number=(id:string,label:string,value:number)=>`<label>${label}<input id="camera-${id}" type="number" step="any" value="${value}" required></label>`;
export const cameraForm=`<form id="camera-settings"><label>追蹤角色 <select id="camera-actor"></select></label>
<label>模式 <select id="camera-mode">${[
 ['tracking','追蹤'],['first_person','第一人稱'],['third_person','第三人稱'],['top_down','俯視'],['fixed','固定'],['free','自由']
].map(([id,label])=>`<option value="${id}">${label}</option>`).join('')}</select></label>
<label>UAT外觀 <select id="camera-pack"><option value="vanilla">原版</option><option value="training">訓練貼圖</option></select></label>
${number('fov','視野角度',50)}<fieldset id="camera-position" hidden><legend>固定／自由位置</legend>
${number('x','X',.5)}${number('y','Y',68.5)}${number('z','Z',-15.5)}${number('yaw','水平角',0)}${number('pitch','俯仰角',45)}
</fieldset><button id="apply-camera">套用原生UAT鏡頭</button></form><p id="camera-result"></p><dl id="camera-values"></dl>`;

export function cameraArgs(actor:string){
 const read=(id:string)=>document.querySelector<HTMLInputElement|HTMLSelectElement>('#camera-'+id)!.value;
 const mode=read('mode'),fov=Number(read('fov'));
 const camera:Record<string,unknown>={camera_id:'uat',mode,resource_pack_id:read('pack'),fov,width:1920,height:1080};
 if(['fixed','free'].includes(mode)){
  const pose:Record<string,unknown>={fov,width:1920,height:1080};
  for(const key of ['x','y','z','yaw','pitch'])pose[key]=Number(read(key));
  camera.pose=pose;
 }else{
  camera.actor_uuid=actor;
  if(['tracking','third_person'].includes(mode))camera.offset=[-3,4,0];
 }
 return camera;
}
