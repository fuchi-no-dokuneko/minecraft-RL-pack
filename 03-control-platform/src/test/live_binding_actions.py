import json,subprocess,sys
from pathlib import Path
from uuid import uuid4
from mcwire.world_pb2 import StepRequest
from live_session import LiveWorld
from control_trace import action_event

root=Path.cwd();folder=root/'fan-out/binding-actions';folder.mkdir(parents=True,exist_ok=True)
t=LiveWorld(sys.argv[1] if len(sys.argv)>1 else 'a','binding-actions-trace');rows=[]
try:
    t.call('Reset',dict(scene='gameplay',config=dict(pickup_species=[]),actors=[dict(key='human',species='human_r',x=0,z=-12,souls=5)]))
    lease=t.acquire('human_r')
    for index,(jump,sprint,sneak,yaw,pitch) in enumerate([(True,True,False,270,-15),(False,False,True,0,0)]):
        frame=dict(lease,move=dict(world_dx=1,world_dz=0,jump=jump,sprint=sprint,sneak=sneak),look=dict(yaw=yaw,pitch=pitch))
        if index==0:frame['operation']=dict(action_type='drop_souls',args_json='{"amount":1}')
        key=str(uuid4());request=dict(identity=dict(request_id=key,world_uuid=t.world['world_uuid'],incarnation=t.world['incarnation'],episode_id=t.world['episode_id']),
            env_session_id=t.env,expected_tick=t.world['tick'],n_ticks=10,actions=[frame])
        source=folder/f'{index}.json';ts=folder/f'{index}.typescript.pb';java=folder/f'{index}.java.pb'
        source.write_text(json.dumps(request))
        subprocess.run(['node','01-contracts-sdk/src/test/encode_action.mjs',str(source),str(ts)],check=True)
        cp='02-minecraft-runtime/build/classes/java/test:02-minecraft-runtime/build/libs/minecraft-runtime-dev.jar'
        subprocess.run([str(root/'.local-tool/jdk/bin/java'),'-cp',cp,'mc.runtime.ActionWireProbe',str(ts),str(java)],check=True)
        decoded=StepRequest.FromString(java.read_bytes());assert decoded==StepRequest.FromString(ts.read_bytes())
        f=decoded.actions[0];assert f.HasField('move') and f.HasField('look')
        actual=dict(lease,move=dict(world_dx=f.move.world_dx,world_dz=f.move.world_dz,jump=f.move.jump,sprint=f.move.sprint,sneak=f.move.sneak),look=dict(yaw=f.look.yaw,pitch=f.look.pitch))
        assert actual['move']==frame['move'] and actual['look']==frame['look']
        if f.HasField('operation'):actual['operation']=dict(action_type=f.operation.action_type,args=json.loads(f.operation.args_json))
        assert f.HasField('operation')==(index==0)
        before=t.actor('human_r')['position'];start=t.world['tick'];result=t.step(10,[actual],request_id=key)
        event=action_event(t.call('GetEvents')['events'],t.world,t.env,actual,key,start,before)
        after=t.actor('human_r')['position'];assert after[0]>before[0]
        if index==0:assert after[1]>before[1] and t.actor('human_r')['skills']['soul_balance']==4
        rows.append(dict(input=request,result=result,event=event))
    print('TYPESCRIPT_PYTHON_JAVA_NATIVE_ACTIONS_PASS')
finally:
    t.close();(folder/'result.json').write_text(json.dumps(rows,indent=2))
