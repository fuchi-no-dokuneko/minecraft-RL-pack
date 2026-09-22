import numpy as np
from .env import CastleEnv
from .rgb_env import RgbEnv


def environment(instance,config):
    args=dict(world_uuid=instance['world_uuid'],job_id='capacity-'+instance['name'])
    if config['observation']!='rgb':return CastleEnv(**args)
    env=RgbEnv(**args,camera_id='train-'+instance['name'])
    env.observation_spec.update(mode='tracking',offset=[-3,4,0],fov=50)
    return env


def timing(env):
    result=env.last_transition
    values=dict(result.get('timings',{}))
    if 'worldlink_roundtrip_ms' in values:
        values['worldlink_residual_ms']=values['worldlink_roundtrip_ms']-values.get('driver_queue_ms',0)-values.get('driver_operation_ms',0)
    frame=getattr(env,'frame_info',None)
    if not frame:return values
    actor=next(a for a in result['observation']['actors'] if a['actor_uuid']==env.actor)
    pose=frame['camera_pose'];target=[a+b for a,b in zip(actor['position'],[-3,4,0])]
    # castle_smoke has a [-16,16] border; tracking keeps a .35-block inset.
    for index in (0,2):target[index]=max(-15.65,min(15.65,target[index]))
    if pose['fov']!=50 or any(abs(pose[k]-v)>1e-6 for k,v in zip(('x','y','z'),target)):
        raise RuntimeError('Capacity camera differs from configured offset/FOV')
    for k in ('gpu_readback','resize'):
        if k+'_ns' in frame:values[k+'_ms']=frame[k+'_ns']/1e6
    for k in ('pixel_pack','pixel_write'):
        if k+'_ns' in frame.get('pixel_timing',{}):values[k+'_ms']=frame['pixel_timing'][k+'_ns']/1e6
    return dict(values,frame_id=frame['frame_id'],camera_id=frame['camera_id'],
        capture_ms=frame['capture_duration_ns']/1e6,
        readback_encode_ms=frame['readback_encode_ns']/1e6,
        decode_ms=frame['decode_duration_ns']/1e6,
        source_size=[frame['source_width'],frame['source_height']],
        payload_bytes=196608)


def stages(steps):
    frames=[s for s in steps if 'frame_id' in s]
    result=dict(rgb_frames=len(frames),frame_identity_errors=len(frames)-len({s['frame_id'] for s in frames}))
    for key in ('cycle_ms','inference_ms','replay_ms','learning_ms','capture_ms','readback_encode_ms','decode_ms','platform_queue_ms',
            'worldlink_roundtrip_ms','worldlink_residual_ms','driver_queue_ms','driver_operation_ms','frame_wait_ms',
            'gpu_readback_ms','resize_ms','pixel_pack_ms','pixel_write_ms'):
        values=[s[key] for s in steps if key in s]
        result[key]=dict(p50=float(np.median(values)),p95=float(np.percentile(values,95))) if values else None
    return result
