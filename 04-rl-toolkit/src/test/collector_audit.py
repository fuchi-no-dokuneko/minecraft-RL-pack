import json
from pathlib import Path
import numpy as np
from mc_rl.observations import castle
from mc_rl.provenance import ProvenanceCallback


class Audit(ProvenanceCallback):
    def __init__(self):
        super().__init__();self.rows=[]

    def _on_step(self):
        super()._on_step()
        raw=self.training_env.get_attr('last_transition')
        for i,(info,result) in enumerate(zip(self.locals['infos'],raw,strict=True)):
            tag=info['provenance'];snapshot=result['observation']
            for key in ('world_uuid','incarnation','episode_id','snapshot_id'):
                assert tag[key]==snapshot[key]
            for key in ('request_id','tick_start','tick_end','event_cursor','terminated','truncated'):
                assert tag[key]==result[key]
            following=castle(snapshot['actors'][0])
            done=bool(self.locals['dones'][i])
            actual=info['terminal_observation'] if done else self.locals['new_obs'][i]
            assert np.array_equal(actual,following)
            if done:
                current=self.training_env.env_method('identity',indices=i)[0]
                assert current['episode_id']!=tag['episode_id']
            self.rows.append(dict(tag,following=following.tolist(),done=done,
                action=int(self.locals['actions'][i]),reward=float(self.locals['rewards'][i]),
                timeout=info['TimeLimit.truncated']))
        return True

    def save(self,path):
        Path(path).write_text(json.dumps(self.rows,indent=2))


def replay_check(buffer,rows):
    expected={r['request_id']:r for r in rows};count=0
    for position in range(buffer.size()):
        for worker in range(buffer.n_envs):
            tag=buffer.provenance[position,worker];row=expected[tag['request_id']]
            for key in tag:assert tag[key]==row[key]
            assert np.array_equal(buffer.next_observations[position,worker],row['following'])
            assert buffer.actions[position,worker,0]==row['action']
            assert buffer.rewards[position,worker]==row['reward']
            assert buffer.dones[position,worker]==row['done']
            assert buffer.timeouts[position,worker]==row['timeout']
            count+=1
    return count
