import time
import numpy as np


def metadata(actors,frame):
    if 'human_appearance' not in frame:return False
    appearance=frame['human_appearance']
    assert {a['actor_uuid'] for a in appearance}=={a['actor_uuid'] for a in actors}
    for rendered in appearance:
        actor=next(a for a in actors if a['actor_uuid']==rendered['actor_uuid'])
        assert rendered['entity_uuid']==actor['entity_uuid']
        assert rendered['entity_age']==actor['entity_age']
        assert rendered['limb_animation']==actor['limb_animation']
        assert rendered['texture'].startswith('minecraft:textures/entity/player/')
        assert rendered['model'] in ('WIDE','SLIM')
    return True


def frozen(t,kind,label,first):
    before=t.world['tick'];time.sleep(1.2)
    second,frame=t.image('uat',f'human-{label}-frozen-{kind}')
    assert t.world['tick']==before==frame['tick']
    return dict(tick=before,wall_seconds=1.2,changed_pixels=int(np.count_nonzero(np.any(first!=second,axis=2))),frame=frame)


def moving(t,label):
    from resource_fixture import pose
    frame=t.acquire('human_r');t.step(10,[dict(frame,move=dict(world_dx=1,world_dz=0))])
    actor=t.actor('human_r');assert actor['limb_animation']['speed']>0
    t.view('uat','vanilla',pose(actor['position'][0],65.3))
    rgb,frame=t.image('uat',f'human-{label}-moving')
    assert metadata(t.world['actors'],frame)
    paused=frozen(t,'moving',label,rgb);assert paused['changed_pixels']==0,paused
    return dict(actor=actor,frame=frame,frozen=paused)
