import json,time
from pathlib import Path
import numpy as np
from PIL import Image
from mc_rl.rgb_env import RgbEnv

world=json.loads(Path('02-minecraft-runtime/data/a/instance.json').read_text())['world_uuid']
env=RgbEnv(world,job_id='border-clock');report={'status':'FAIL'}
try:
    env.observation_spec.update(mode='fixed',pose=dict(x=.5,y=65.62,z=-14,yaw=180,pitch=0,fov=70))
    first,_=env.reset(seed=11);assert env.observation_space.contains(first)
    report['first']=env.frame_info
    Image.fromarray(first).save('fan-out/border-clock-tick0.png')
    time.sleep(1.2);waited=env.synchronize()
    frozen_changes=int(np.any(first!=waited,axis=2).sum())
    report['frozen_pixel_changes']=frozen_changes
    report['waited']=env.frame_info
    for name in ('first','waited'):
        assert report[name]['render_state_applied']==report[name]['render_state']
    assert env.world['tick']==0 and frozen_changes==0,frozen_changes
    following,_,terminated,truncated,_=env.step(0)
    assert not terminated and not truncated and env.world['tick']==10
    assert env.frame_info['camera_pose']==report['first']['camera_pose']
    stepped_changes=int(np.any(first!=following,axis=2).sum())
    assert stepped_changes>0
    assert env.frame_info['render_state_applied']==env.world['render_state']
    report.update(frozen_pixel_changes=frozen_changes,
        stepped_pixel_changes=stepped_changes,following=env.frame_info)
    Image.fromarray(following).save('fan-out/border-clock-tick10.png')
    reset,_=env.reset(seed=11)
    reset_changes=int(np.any(first!=reset,axis=2).sum())
    report.update(reset_pixel_changes=reset_changes,reset=env.frame_info)
    assert reset_changes==0 and env.frame_info['render_state_applied']==env.world['render_state']
    report['status']='PASS'
    print('NATIVE_BORDER_CLOCK_PASS',frozen_changes,stepped_changes)
finally:
    env.close();Path('fan-out/border-clock.json').write_text(json.dumps(report,indent=2))
