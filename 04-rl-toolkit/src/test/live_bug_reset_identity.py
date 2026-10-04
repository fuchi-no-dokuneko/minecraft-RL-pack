import json
from pathlib import Path
from mc_rl.env import CastleEnv

identity=json.loads(Path('02-minecraft-runtime/data/a/instance.json').read_text())
env=CastleEnv(identity['world_uuid'],job_id='bug-reset-identity');rows=[]
try:
    for key in ['original','replacement']:
        observation,info=env.reset(seed=11,options=dict(actors=[dict(key=key,species='witch_r',x=.5,z=-14.5)]))
        before=dict(actor_uuid=env.actor,actor_session_id=env.actor_session,**info)
        result=env.step(1);after=result[4]
        assert all(after[k]==info[k] for k in ('world_uuid','incarnation','episode_id','job_id'))
        assert result[0][2]<observation[2] and after['actual_ticks']==10
        rows.append(dict(before=before,after=after))
    assert rows[0]['before']['actor_uuid']!=rows[1]['before']['actor_uuid']
    assert rows[0]['before']['actor_session_id']!=rows[1]['before']['actor_session_id']
    Path('fan-out/mc185-gym-reset.json').write_text(json.dumps(dict(status='PASS',rows=rows),indent=2))
    print('BUG_12_13_NATIVE_GYM_PASS')
finally:env.close()
