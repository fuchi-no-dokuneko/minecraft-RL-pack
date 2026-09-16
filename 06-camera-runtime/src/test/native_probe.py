import json
import time
from pathlib import Path
from native_keys import Keys
from mc_contracts.client import Client


class Probe:
    def __init__(self):
        self.keys=Keys();self.client=Client();self.trace=[]
    def read(self):
        value=json.loads(Path('06-camera-runtime/data/uat/input-state.json').read_text())
        self.trace.append(value);return value
    def wait(self,condition):
        end=time.monotonic()+10
        while time.monotonic()<end:
            value=self.read()
            if condition(value):return value
            time.sleep(.1)
        raise AssertionError(self.trace[-1])
    def click(self,x,y):
        self.keys.move(x,y);self.keys.button(1,True);time.sleep(.1);self.keys.button(1,False)
    def menu(self,row):
        self.keys.focus();self.keys.tap('F6');time.sleep(.4);self.click(960,130+50*row)
    def step(self,n=1):
        before=self.read()['tick']
        if n==10:self.keys.key('Shift_L',True)
        self.keys.tap('F7')
        value=self.wait(lambda s:s['tick']==before+n)
        self.keys.key('Shift_L',False);return value
    def button(self,n):
        self.keys.button(n,True);time.sleep(.12);self.keys.button(n,False);time.sleep(.2)
    def close(self,name):
        self.keys.key('space',False);self.keys.key('Shift_L',False)
        self.keys.close();self.client.close()
        Path(f'fan-out/{name}-states.json').write_text(json.dumps(self.trace,indent=2))
