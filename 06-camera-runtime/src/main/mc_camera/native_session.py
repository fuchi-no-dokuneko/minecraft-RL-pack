from mc_contracts.client import Client


class NativeSession:
    def __init__(self,url):
        self.client=Client(url)
        self.world=None
        self.env=''
        self.lease=None
        self.actor=None
        self.code='READY'
        self.feedback=''
        self.receipt={}

    def call(self,op,args=None):
        result=self.client.call(self.world,op,args,self.env)
        self.code=result['code']
        if 'observation' in result:self.world.update(result['observation'])
        return result

    def acquire(self,actor_id):
        self.release()
        result=self.call('AcquireEnvironment',dict(job_id='native-user',mode='MANUAL'))
        if result['code']!='OK':return
        self.env=result['env_session_id']
        result=self.call('AcquireActor',dict(actor_uuid=actor_id,controller_id='native-user'))
        if result['code']!='OK':
            code=result['code'];self.release();self.code=code;return
        self.lease=dict(actor_uuid=actor_id,actor_session_id=result['actor_session_id'])
        self.actor=next(a for a in self.world['actors'] if a['actor_uuid']==actor_id)
        self.call('SetCamera',dict(camera_id='uat',mode='first_person',actor_uuid=actor_id,fov=70))

    def input(self,value):
        if not self.lease:return
        if value.get('actor_session_id')!=self.lease['actor_session_id']:
            self.code='CONTROL_CONFLICT';return
        frame=dict(self.lease,**value.get('frame',{}))
        if self.world['mode']=='PLAY':
            result=self.call('Act',dict(frame=frame,duration_ticks=6))
        elif value.get('step_ticks'):
            result=self.call('Step',dict(expected_tick=self.world['tick'],
                n_ticks=value['step_ticks'],actions=[frame]))
        else:return
        if 'operation' in frame:
            self.feedback=frame['operation']['action_type']+': '+result['code']
            self.receipt=dict(input_id=value.get('input_id'),code=result['code'],
                applied_tick=result.get('tick_end',result.get('applied_tick',self.world['tick'])))
        if result['code'] in {'CONTROL_CONFLICT','STALE_EPISODE','WORLD_UNAVAILABLE'}:
            self.lease=None;self.actor=None

    def release(self):
        self.feedback=''
        if self.lease:
            self.call('ReleaseActor',dict(self.lease,next_mode='EXTERNAL_WAIT'))
        self.lease=None;self.actor=None
        if self.env:
            result=self.call('ReleaseEnvironment',dict(mode=self.world['mode']))
            if result['code']=='BUSY':raise RuntimeError('BUSY')
        self.env=''

    def heartbeat(self):
        if self.env:
            result=self.call('Heartbeat',dict(actors=[self.lease] if self.lease else []))
            if result['code']=='CONTROL_CONFLICT':self.env='';self.lease=None;self.actor=None
