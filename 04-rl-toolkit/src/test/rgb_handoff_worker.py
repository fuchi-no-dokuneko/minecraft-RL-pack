import json,sys,time
from pathlib import Path
import numpy as np
from PIL import Image
from mc_rl.rgb_env import RgbEnv
from mc_rl.transitions import collect_step

ticket=json.loads(Path(sys.argv[1]).read_text());report={}
env=RgbEnv(ticket['world_uuid'],job_id='gym-handoff')
try:
    obs,info=env.resume_episode(ticket['actor_uuid'],ticket['actor_session_id'],
        episode_id=ticket['episode_id'],seed=ticket['episode_seed'])
    assert info['tick']==ticket['tick']==10 and env.observation_space.contains(obs)
    assert env.frame_info['camera']['actor_uuid']==ticket['actor_uuid']
    assert env.frame_info['tick']==10 and env.frame_info['episode_id']==ticket['episode_id']
    report['resumed']=dict(info=info,frame=env.frame_info)
    Image.fromarray(obs).save('fan-out/rgb-handoff-resumed.png')
    before=obs.copy();frame_id=env.frame_info['frame_id']
    env._call('SetCamera',dict(camera_id='uat',mode='top_down',actor_uuid=env.actor))
    time.sleep(1.2);env.synchronize()
    Image.fromarray(env.image).save('fan-out/rgb-handoff-waited.png')
    assert env.world['tick']==10 and env.frame_info['frame_id']!=frame_id
    assert env.frame_info['camera_id']=='train' and env.frame_info['camera']['mode']=='first_person'
    changes=int(np.any(before!=env.image,axis=2).sum())
    report['wait']=dict(tick=10,pixel_changes=changes,frame=env.frame_info)
    assert changes==0,report['wait']
    before_cells=set(map(tuple,env.world['visited_cells']))
    obs,reward,terminated,truncated,result=collect_step(env,2)
    assert env.observation_space.contains(obs) and not terminated and not truncated
    assert result['episode_id']==ticket['episode_id'] and result['tick_start']==10 and result['tick_end']==20
    assert env.frame_info['tick']==20 and env.frame_info['snapshot_id']==result['snapshot_id']
    after_cells=set(map(tuple,env.world['visited_cells']))
    assert before_cells<=after_cells and reward==.01*len(after_cells-before_cells)
    report['step']=dict(info=result,frame=env.frame_info,reward=reward)
    Image.fromarray(obs).save('fan-out/rgb-handoff-stepped.png')
    returned=env.handoff('mcp-return');returned['visited_cells']=env.world['visited_cells']
    report.update(status='PASS',ticket=returned)
    print('RGB_GYM_RESUME_STEP_HANDOFF_PASS',returned['tick'])
finally:
    env.close();Path(sys.argv[2]).write_text(json.dumps(report,indent=2))
