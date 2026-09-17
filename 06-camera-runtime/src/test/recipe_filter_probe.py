import time,subprocess
from pathlib import Path
from recipe_probe import RecipeProbe


class FilterProbe(RecipeProbe):
    def __init__(self):super().__init__();self.filters=[]
    def panel(self,condition=lambda p:True):
        end=time.monotonic()+10
        while time.monotonic()<end:
            view=self.inventory();panel=view.get('recipe_panel',{})
            if condition(panel):self.filters.append(view);return view
            time.sleep(.05)
        raise AssertionError(('RECIPE_FILTER_TIMEOUT',panel))
    def search(self,text):
        view=self.inventory();tick=self.read()['tick']
        self.point(view,view['left']-120,view['top']+24)
        self.keys.key('Control_L',True);self.keys.tap('a');self.keys.key('Control_L',False)
        self.keys.tap('BackSpace')
        for char in text:self.keys.tap('space' if char==' ' else char)
        view=self.panel(lambda p:p.get('query')==text)
        assert self.read()['tick']==tick
        return view
    def filter_click(self,y):
        view=self.inventory();self.point(view,view['left']-90,view['top']+y);time.sleep(.2)
        return self.panel()
    def capture(self,name):
        image=Path('/mnt/agnet/AI-agent-media/process-cache/minecraft-seven-modules')/(name+'.png')
        subprocess.run(['/mnt/agnet/AI-agent/Common-script/pc-capscreen',str(image)],check=True);return str(image)
