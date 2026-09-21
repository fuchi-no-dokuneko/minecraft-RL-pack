import numpy as np
from .env import CastleEnv
from .rgb_env import RgbEnv


def environment(instance,config):
    args=dict(world_uuid=instance['world_uuid'],job_id='capacity-'+instance['name'])
    if config['observation']!='rgb':return CastleEnv(**args)
    env=RgbEnv(**args,camera_id='train-'+instance['name'])
    env.observation_spec.update(mode='tracking',pose=dict(offset=[-3,4,0],fov=50))
    return env


def timing(env):
    result=env.last_transition
    values=dict(result.get('timings',{}))
    if 'worldlink_roundtrip_ms' in values:
        values['worldlink_residual_ms']=values['worldlink_roundtrip_ms']-values.get('driver_queue_ms',0)-values.get('driver_operation_ms',0)
    frame=getattr(env,'frame_info',None)
    if not frame:return values
    return dict(values,frame_id=frame['frame_id'],camera_id=frame['camera_id'],
        capture_ms=frame['capture_duration_ns']/1e6,
        readback_encode_ms=frame['readback_encode_ns']/1e6,
        decode_ms=frame['decode_duration_ns']/1e6,
        source_size=[frame['source_width'],frame['source_height']],
        payload_bytes=196608)


def stages(steps):
    frames=[s for s in steps if 'frame_id' in s]
    result=dict(rgb_frames=len(frames),frame_identity_errors=len(frames)-len({s['frame_id'] for s in frames}))
    for key in ('capture_ms','readback_encode_ms','decode_ms','platform_queue_ms',
            'worldlink_roundtrip_ms','worldlink_residual_ms','driver_queue_ms','driver_operation_ms','frame_wait_ms'):
        values=[s[key] for s in steps if key in s]
        result[key]=dict(p50=float(np.median(values)),p95=float(np.percentile(values,95))) if values else None
    return result
