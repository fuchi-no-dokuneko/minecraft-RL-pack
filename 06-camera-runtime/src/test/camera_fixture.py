import json,time
from pathlib import Path
from live_session import LiveWorld


def optional_fields(value):
    if isinstance(value,dict):
        return {k:optional_fields(v) for k,v in value.items() if v is not None}
    if isinstance(value,list):return [optional_fields(v) for v in value]
    return value


def comparable(view):
    out={k:view.get(k) for k in ('world_uuid','incarnation','episode_id','tick','dimension_id','camera','camera_pose')}
    # RPC omits optional null fields; the native payload preserves them.
    out['actors']=[dict(a,vehicle_uuid=a.get('vehicle_uuid')) for a in view.get('actors',[])]
    return optional_fields(out)


class CameraWorld(LiveWorld):
    def control(self, actor):
        result=self.call('AcquireActor',dict(actor_uuid=actor,controller_id='camera-test'))
        frame=dict(actor_uuid=actor,actor_session_id=result['actor_session_id'])
        self.leases.append(frame)
        return frame

    def view(self, **config):
        result=self.call('SetCamera',dict(camera_id='uat',**config))
        return self.rendered(result['view'])

    def rendered(self, expected=None):
        if expected is None:
            expected=next(v for v in self.call('GetCameras')['cameras'] if v['camera_id']=='uat')
        deadline=time.monotonic()+10
        path=Path('06-camera-runtime/data/uat/view.json')
        while time.monotonic()<deadline:
            try:
                actual=json.loads(path.read_text())
                if actual.get('rendered_ns') and comparable(actual)==comparable(expected):
                    for k,v in actual['camera_pose'].items():
                        assert abs(actual['rendered_pose'][k]-v)<.0001,(k,actual)
                    return actual
            except (FileNotFoundError,json.JSONDecodeError):pass
            time.sleep(.05)
        raise AssertionError(dict(expected=expected,actual=json.loads(path.read_text()) if path.exists() else None))

    def item(self, frame, item):
        self.step(1,[dict(frame,operation=dict(action_type='storage',args=dict(
            operation='withdraw',human_r_uuid=frame['actor_uuid'],item=item)))])
