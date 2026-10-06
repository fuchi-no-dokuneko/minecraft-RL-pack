"""Camera-only UAT footage with checked native identities and source events."""
import json,sys,time
from pathlib import Path
from gameplay_probe import GameplayProbe
from debug_probe import config,wait,MEDIA,screenshot
import debug_recording
from uat_recording import camera,ready


class Demo(GameplayProbe):
    def __init__(self,name):
        super().__init__('b','uat20261006-demo-'+name)
        self.name=name+'-'+str(time.time_ns());self.clip=None;self.marks=[]

    def view(self,position,target,actor=None,fov=60):
        config(actor_uuid=actor or self.actor()['actor_uuid'])
        camera(self,position,target,fov);wait(self.world)

    def begin(self):
        debug_recording.start(self.name);self.clip=self.name

    def mark(self,label,seconds=2):
        ready(self);panel=wait(self.world)
        self.marks.append(dict(label=label,recorded_ns=time.monotonic_ns(),tick=self.world['tick'],
            episode_id=self.world['episode_id'],debug=panel))
        time.sleep(seconds)

    def animate(self,ticks,frames=None):
        for index in range(ticks):
            self.step(1,frames if index==0 else None)
            ready(self);time.sleep(.05)

    def finish(self):
        error=sys.exc_info()[1]
        try:
            recording=debug_recording.stop(self.clip) if self.clip else None;self.clip=None
            folder=MEDIA/'recordings'/self.name;folder.mkdir(parents=True,exist_ok=True)
            out=dict(clip=self.name,status='FAIL' if error else 'PASS',error=repr(error) if error else None,
                recording=recording,marks=self.marks,
                events=self.events(),world=self.world)
            (folder/'game-evidence.json').write_text(json.dumps(out,indent=2))
            print('DEMO_RECORDED',self.name,flush=True)
        finally:self.close()


def operation(frame,kind,**args):
    return dict(frame,operation=dict(action_type=kind,args=args))
