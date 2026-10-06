"""Native experience-orb-style souls move in real water; balances conserve."""
from demo_capture import Demo,operation
from soul_water_case import reset,state

t=Demo('soul-water')
try:
    reset(t,height=65.25)
    t.view((1.5,75,-11.5),(1.5,64,-11.5),fov=50)
    before=state(t);t.begin();t.mark('Five ground soul stones before water movement',3)
    for _ in range(30):
        t.step(10);t.mark('Native water physics advances only on game ticks',.15)
    after=state(t)
    assert after['position'][0]>before['position'][0]+1 and after['count']==before['count']==5
    t.mark('Water moved the resource; quantity remains five',4)
finally:t.finish()

t=Demo('soul-trade')
try:
    t.call('Reset',dict(scene='gameplay',actors=[
        dict(key='witch',species='witch_r',x=.5,z=-12.5,souls=5),
        dict(key='human',species='human_r',x=4.5,z=-12.5)],config=dict(pickup_species=[])))
    f=t.acquire();human=t.actor('human_r')['actor_uuid']
    t.view((1,72,-15.5),(1,64,-11.5),fov=70)
    t.begin();t.mark('Witch owns five souls',2)
    t.step(1,[operation(f,'trade_souls',recipient_actor_uuid=human,amount=3)])
    assert t.actor()['skills']['soul_balance']==2 and t.actor('human_r')['skills']['soul_balance']==3
    t.mark('Transfer three: witch two, human three',3)
    t.animate(10,[operation(f,'drop_souls',amount=2)])
    assert t.world['ground_souls']+sum(a['skills']['soul_balance'] for a in t.world['actors'])==5
    t.mark('Drop two; ground plus held total remains five',4)
finally:t.finish()
