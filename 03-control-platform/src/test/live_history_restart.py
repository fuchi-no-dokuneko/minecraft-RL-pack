import json
from pathlib import Path
from mc_contracts.client import Client

with Path('fan-out/history-retention-steps.jsonl').open() as stream:original=json.loads(next(stream))
instance=json.loads(Path('02-minecraft-runtime/data/b/instance.json').read_text())
client=Client()
try:
    world=client.wait_world(instance['world_uuid'],instance['incarnation'],timeout=180)
    before=client.call(world,'Observe');assert before['code']=='OK'
    previous=original['result']
    old=dict(world_uuid=previous['world_uuid'],incarnation=previous['incarnation'],
        episode_id=previous['observation']['episode_id'])
    retry=client.call(old,'Step',original['args'],request_id=original['request_id'])
    assert retry['code']=='STALE_REQUEST' and retry['reason']=='RESULT_EXPIRED'
    after=client.call(world,'Observe');assert after['code']=='OK'
    for key in ('episode_id','tick','actors'):
        assert before['observation'][key]==after['observation'][key]
    Path('fan-out/history-retention-restart.json').write_text(json.dumps(dict(
        before=before,retry=retry,after=after,status='PASS'),indent=2))
    print('NATIVE_HISTORY_RETRY_AFTER_PLATFORM_RESTART_PASS',after['observation']['tick'])
finally:client.close()
