import json
from mc_contracts.client import Client


class SystemSessions:
    def __init__(self, identity, folder, run):
        self.client, self.identity, self.folder = Client(), identity, folder
        self.run = run
        self.world, self.env, self.actors, self.trace = None, '', [], []

    def call(self, operation, args=None):
        result = self.client.call(self.world, operation, args, self.env)
        self.trace.append(dict(operation=operation, args=args, result=result))
        if 'observation' in result:self.world.update(result['observation'])
        return result

    def refresh(self):
        self.world = next((w for w in self.client.worlds()
            if all(w.get(k) == v for k, v in self.identity.items())
            and w['connected'] and w['ready']), None)

    def pump(self):
        self.refresh()
        if self.world is None:return
        control=self.run/'system-control.json'
        if not control.exists():return
        try:episode=json.loads(control.read_text())['episode_id']
        except json.JSONDecodeError:return
        if self.world['episode_id']!=episode:return
        if not self.env:
            result = self.call('AcquireEnvironment', dict(job_id='native-system-replay', mode='MANUAL'))
            if result['code'] in {'BUSY', 'STALE_EPISODE'}:return
            assert result['code'] == 'OK', result
            self.env = result['env_session_id']
        for actor in self.world['actors']:
            if actor['species'] not in {'human_r', 'witch_r'}:continue
            if any(a['actor_uuid'] == actor['actor_uuid'] for a in self.actors):continue
            result = self.call('AcquireActor', dict(actor_uuid=actor['actor_uuid'], controller_id='system-replay'))
            if result['code'] in {'BUSY', 'STALE_EPISODE'}:return
            assert result['code'] == 'OK', result
            self.actors.append(dict(actor_uuid=actor['actor_uuid'], actor_session_id=result['actor_session_id']))
        result = self.call('Heartbeat', dict(actors=self.actors))
        assert result['code'] in {'OK', 'STALE_EPISODE'}, result
        if result['code']=='OK':
            temporary=self.run/'system-authorized.tmp'
            temporary.write_text(json.dumps(dict(episode_id=episode,env_session_id=self.env,actors=self.actors)))
            temporary.replace(self.run/'system-authorized.json')

    def close(self):
        try:
            self.refresh()
            if self.world and self.env:
                for actor in self.actors:self.call('ReleaseActor', dict(actor, next_mode='EXTERNAL_WAIT'))
                self.call('ReleaseEnvironment', dict(mode='FROZEN'))
        finally:
            (self.folder/'sessions.json').write_text(json.dumps(self.trace, indent=2))
            self.client.close()
