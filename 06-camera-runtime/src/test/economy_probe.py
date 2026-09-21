import json,time,subprocess
from pathlib import Path
from native_probe import Probe

class EconomyProbe(Probe):
    def view(self,condition=lambda v:v['open']):
        end=time.monotonic()+10
        while time.monotonic()<end:
            try:
                v=json.loads(Path('06-camera-runtime/data/uat/economy-view.json').read_text())
                if condition(v):return v
            except (OSError,ValueError):pass
            time.sleep(.05)
        raise AssertionError(('ECONOMY_VIEW_TIMEOUT',v))

    def point(self,x,y):
        v=self.view();self.click(round((v['left']+x)*v['window_width']/v['screen_width']),
            round((v['top']+y)*v['window_height']/v['screen_height']))

    def amount(self,number):
        self.point(70,75);self.keys.key('Control_L',True);self.keys.tap('a');self.keys.key('Control_L',False)
        self.keys.tap('BackSpace')
        for char in str(number):self.keys.tap(char)
        return self.view(lambda v:v['amount']==str(number))

    def queue(self):
        before=self.read();self.point(75,125);self.view(lambda v:v['busy'])
        assert self.read()['tick']==before['tick']

    def apply(self,code='OK'):
        before=self.read();previous=before.get('receipt',{}).get('input_id')
        self.keys.tap('F7')
        value=self.wait(lambda s:s.get('receipt',{}).get('input_id')!=previous and s.get('receipt',{}).get('code')==code)
        assert value['tick']==before['tick']+(code=='OK'),value
        self.view(lambda v:not v['busy']);return value

    def actor(self,state=None):
        state=state or self.read()
        return next(a for a in state['actors'] if a['actor_uuid']==state['lease']['actor_uuid'])

    def call(self,op,args=None):
        state=self.read();return self.client.call(state,op,args,state['env_session_id'])

    def capture(self,name):
        p=Path('/mnt/agnet/AI-agent-media/process-cache/minecraft-seven-modules')/(name+'.png')
        subprocess.run(['/mnt/agnet/AI-agent/Common-script/pc-capscreen',str(p)],check=True);return str(p)
