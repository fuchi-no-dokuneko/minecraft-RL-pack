import json
from pathlib import Path
import time
from native_probe import Probe


class StorageProbe(Probe):
    path=Path('06-camera-runtime/data/uat/storage-view.json')

    def view(self,condition=lambda v:v['open'] and v['ready']):
        end=time.monotonic()+10
        while time.monotonic()<end:
            try:
                value=json.loads(self.path.read_text())
                if condition(value):return value
            except (OSError,ValueError):pass
            time.sleep(.05)
        raise AssertionError('Native storage view did not match')

    def click_at(self,x,y,view):
        self.click(round((view['left']+x)*view['window_width']/view['screen_width']),
                   round((view['top']+y)*view['window_height']/view['screen_height']))

    def slot(self,index,shift=False):
        before=self.read();view=self.view()
        slot=next(s for s in view['slots'] if s['slot']==index)
        assert slot['stack'] is not None
        if shift:self.keys.key('Shift_L',True)
        self.click_at(slot['x']+10,slot['y']+10,view);self.keys.key('Shift_L',False)
        self.view(lambda v:v['open'] and v['busy']);time.sleep(.2)
        assert self.read()['tick']==before['tick'],'Queued click advanced frozen world'

    def apply(self,code='OK'):
        before=self.read();previous=before.get('receipt',{}).get('input_id')
        page_id=self.view()['page']['input_id']
        self.keys.tap('F7')
        state=self.wait(lambda s:s.get('receipt',{}).get('input_id')!=previous)
        assert state['receipt']['code']==code,state
        assert state['tick']==before['tick']+(1 if code=='OK' else 0),state
        self.view(lambda v:v['ready'] and not v['busy'] and v['page'].get('tick')==state['tick'] and v['page']['input_id']!=page_id)
        return state

    def control_call(self,op,args=None):
        s=self.read();result=self.client.call(s,op,args,s['env_session_id'])
        assert result['code']=='OK',result
        return result

    def button(self,index):
        self.click_at((16,96,176,400)[index]+38,188,self.view())

    def count(self,item):
        s=self.read();a=next(a for a in s['actors'] if a['actor_uuid']==s['lease']['actor_uuid'])
        return sum(i['stack']['count'] for i in a['inventory'] if i['stack']['item_id']==item)

    def find(self,item,inventory=False):
        return next(s['slot'] for s in self.view()['slots'] if (s['slot']>=100)==inventory and s['stack'] and s['stack']['item_id']==item)
