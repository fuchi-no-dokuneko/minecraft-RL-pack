import json
from pathlib import Path
from uuid import uuid4
from enchant_probe import EnchantProbe

t=EnchantProbe('a','enchanting-trace');out={'cases':[]};path=Path('fan-out/enchanting-result.json')


def rejected(frame,code):
    before=t.actor('human_r');tick=t.world['tick'];result=t.step(1,[frame],code=code)
    assert result['actual_ticks']==0;t.call('Observe')
    assert t.world['tick']==tick and t.actor('human_r')==before


try:
    for mode in ('SPRINT','FROZEN','SPRINT'):
        before=t.setup(mode);screen=before['player_screen'];menu=screen['enchanting']
        assert menu['options'][0]['available']
        rejected(t.use('screen_button',button=3),'CONFIG_INVALID')
        key=str(uuid4());args=dict(expected_tick=t.world['tick'],n_ticks=1,actions=[t.use('screen_button',button=0)])
        first=t.call('Step',args,request_id=key)
        for _ in range(2):assert t.call('Step',args,request_id=key)==first
        after=t.actor('human_r');ench=after['player_screen']['enchanting']
        assert ench['player_level']==menu['player_level']-1 and ench['lapis_count']==menu['lapis_count']-1
        item=next(v['stack'] for v in after['player_screen']['slots'] if v['slot']==0)
        assert item['components']['minecraft:enchantments']['levels']
        events=[v for v in t.events() if v['event_type']=='PLAYER_INTERACT' and v['payload'].get('request_id')==key]
        assert len(events)==1
        rejected(t.use('screen_button',button=0),'ACTION_UNSUPPORTED')
        stale=t.use('screen_button',button=0);t.step(1,[t.use('close_container')]);rejected(stale,'STALE_SCREEN')
        out['cases'].append(dict(mode=mode,before=before,after=after,item=item,event=events[0]))
    for case in out['cases'][1:]:
        assert out['cases'][0]['item']==case['item']
        for phase in ('before','after'):
            assert out['cases'][0][phase]['body']['experience']==case[phase]['body']['experience']
    for xp,lapis in ((False,True),(True,False)):
        t.setup(experience=xp,lapis=lapis);rejected(t.use('screen_button',button=0),'INSUFFICIENT_RESOURCE')
    t.call('Reset');assert t.actor('human_r')['body']['experience']['level']==0
    out['status']='PASS';print('NATIVE_ENCHANTING_COST_RETRY_REJECTIONS_REPLAY_PASS',flush=True)
except Exception as error:out.update(status='FAIL',error=repr(error));raise
finally:path.write_text(json.dumps(out,indent=2));t.close()
