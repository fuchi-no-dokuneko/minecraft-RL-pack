import base64,json,time
from pathlib import Path
from PIL import Image
from frame_trace import FrameWorld
from observer_fixture import fixture,facts,normalize
from system_compare import canonical


class ObserverTrial(FrameWorld):
    def events(self):
        out=[];cursor=0
        while True:
            page=self.call('GetEvents',dict(after=cursor))['events'];out.extend(page)
            if len(page)<100:return out
            cursor=page[-1]['event_seq']

    def capture(self,label):
        before=self.world['tick']
        frame=self.call('Observe',dict(observation=dict(rgb=True,camera_id='train')))['frame']
        assert frame['world_uuid']==self.world['world_uuid'] and frame['tick']==before
        assert frame['episode_id']==self.world['episode_id'] and frame['shape']==[256,256,3]
        assert frame['captured_ns']>frame['resource_ready_ns']
        Image.frombytes('RGB',(256,256),base64.b64decode(frame['rgb'])).save(f'fan-out/observer-{label}.png')
        return {k:v for k,v in frame.items() if k!='rgb'}

    def run(self,label,render):
        self.release_actors();self.call('Reset',fixture());self.call('SetConfig',dict(mode='SPRINT'))
        witch=self.acquire('witch_r');self.acquire('human_r');frames=[]
        if render:
            self.call('SetCamera',dict(camera_id='train',mode='top_down',actor_uuid=witch['actor_uuid']))
            end=time.monotonic()+180;path=Path('06-camera-runtime/data/train/view.json')
            while time.monotonic()<end:
                try:
                    value=json.loads(path.read_text())
                    if value.get('world_uuid')==self.world['world_uuid'] and value.get('episode_id')==self.world['episode_id']:break
                except (FileNotFoundError,json.JSONDecodeError):pass
                time.sleep(.2)
            else:raise AssertionError('OBSERVER_NOT_READY')
            frames.append(self.capture('start'))
        rows=[facts(self.world)]
        for i in range(60):
            action=dict(witch)
            if i==0:action['operation']=dict(action_type='cast_potion',args=dict(potion_kind='SUMMON',launch_direction=dict(x=0,y=0,z=1)))
            self.step(10,[action]);rows.append(facts(self.world))
        if render:frames.append(self.capture('end'))
        events=canonical(dict(deaths=self.world['deaths'],events=self.events()))['events']
        result=normalize(dict(rows=rows,events=events))
        Path(f'fan-out/observer-{label}-facts.json').write_text(json.dumps(result))
        return result,frames
