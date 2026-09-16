import json
from pathlib import Path
import time
from native_probe import Probe


class InventoryProbe(Probe):
    path=Path('06-camera-runtime/data/uat/inventory-view.json')

    def inventory(self,opened=True):
        end=time.monotonic()+10
        while time.monotonic()<end:
            try:
                view=json.loads(self.path.read_text())
                if view['open']==opened:return view
            except (OSError,ValueError):pass
            time.sleep(.1)
        raise AssertionError('Native inventory open state did not match')

    def screen(self,state=None):
        state=state or self.read()
        actor=next(a for a in state['actors'] if a['actor_uuid']==state['lease']['actor_uuid'])
        return actor['player_screen']

    def slot(self,index,shift=False):
        before=self.read();view=self.inventory()
        end=time.monotonic()+10
        while view['view']!=self.screen(before) and time.monotonic()<end:
            time.sleep(.05);view=self.inventory()
        assert view['view']==self.screen(before),'Client inventory view is stale'
        slot=next(s for s in view['view']['layout'] if s['slot']==index)
        x=(view['left']+slot['x']+8)*view['window_width']/view['screen_width']
        y=(view['top']+slot['y']+8)*view['window_height']/view['screen_height']
        if shift:self.keys.key('Shift_L',True)
        self.click(round(x),round(y));self.keys.key('Shift_L',False)
        time.sleep(.2);assert self.read()['tick']==before['tick'],'Click advanced frozen world'
        self.step()
        return self.wait(lambda s:s.get('receipt',{}).get('applied_tick')==before['tick']+1)
