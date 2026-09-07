import * as T from 'three';
import {el} from './api.js';
const host=el('viewport'),scene=new T.Scene();
scene.background=new T.Color('#20383c');
const camera=new T.PerspectiveCamera(55,1,0.1,200);
const renderer=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});
renderer.setPixelRatio(1);host.appendChild(renderer.domElement);
scene.add(new T.HemisphereLight(0xe4f1dd,0x394943,2.2));
const sun=new T.DirectionalLight(0xffecc1,3);sun.position.set(15,30,10);scene.add(sun);
const group=new T.Group();scene.add(group);
const colors={grass_block:0x759463,stone:0x849398,stone_bricks:0xa0b0a2,
 oak_planks:0xba9870,redstone_lamp:0xe6b763,redstone_wire:0xb44336,
 glass:0x80c6d0,chest:0xa17646};
const cube=new T.BoxGeometry(1,1,1);
let snapshot;
export function draw(s){
 snapshot=s;
 for(const child of [...group.children]){child.material.dispose();group.remove(child);}
 for(const b of s.blocks||[]){
   const name=b.id?.split(':')[1];if(name==='air')continue;
   const mesh=new T.Mesh(cube,new T.MeshLambertMaterial({color:colors[name]??0x879780}));
   mesh.position.set(b.x+.5,b.y+60.5,b.z+.5);group.add(mesh);
 }
 for(const a of s.actors||[]){
   const body=new T.Mesh(new T.BoxGeometry(.65,1.6,.65),new T.MeshLambertMaterial({color:a.faction==='blue'?0x52b9d9:0xcc7358}));
   body.position.set(a.x,a.y+60.8,a.z);group.add(body);
 }
 resize();
}
function resize(){renderer.setSize(host.clientWidth,host.clientHeight);camera.aspect=host.clientWidth/host.clientHeight;camera.updateProjectionMatrix();}
new ResizeObserver(resize).observe(host);
function frame(){
 const target=snapshot?.actors?.find(x=>x.actor_id===el('actor').value);
 const x=target?.x||0,z=target?.z||0;
 if(el('camera').value==='follow'){camera.position.set(x+8,8,z+10);camera.lookAt(x,1,z);}
 else if(el('camera').value==='top'){camera.position.set(6,45,7);camera.lookAt(6,0,6);}
 else{camera.position.set(30,26,37);camera.lookAt(5,0,5);}
 renderer.render(scene,camera);requestAnimationFrame(frame);
}frame();
