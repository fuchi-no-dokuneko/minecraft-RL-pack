import time
from inventory_probe import InventoryProbe


class RecipeProbe(InventoryProbe):
    page=0
    def point(self,view,x,y):
        self.click(round(x*view['window_width']/view['screen_width']),
                   round(y*view['window_height']/view['screen_height']))

    def recipe(self,recipe_id,all=False):
        before=self.read();view=self.inventory()
        end=time.monotonic()+10
        while view['view']!=self.screen(before) and time.monotonic()<end:
            time.sleep(.1);view=self.inventory()
        assert view['view']==self.screen(before),'Recipe view is stale'
        index=view['recipe_panel']['recipe_ids'].index(recipe_id)
        self.page=view['recipe_panel']['page']
        target=index//25
        while self.page!=target:
            forward=self.page<target
            self.point(view,view['left']-148+(120 if forward else 12),view['top']+206)
            self.page+=1 if forward else -1;time.sleep(.15)
        index%=25
        if all:self.keys.key('Shift_L',True)
        self.point(view,view['left']-148+16+(index%5)*24,view['top']+80+(index//5)*24)
        self.keys.key('Shift_L',False);time.sleep(.2)
        assert self.read()['tick']==before['tick'],'Recipe click advanced frozen world'
        self.step()
        return self.wait(lambda s:s.get('receipt',{}).get('applied_tick')==before['tick']+1)

    def count(self,item):
        state=self.read();actor=next(a for a in state['actors'] if a['actor_uuid']==state['lease']['actor_uuid'])
        return sum(s['stack']['count'] for s in actor['inventory'] if s['stack']['item_id']==item)
