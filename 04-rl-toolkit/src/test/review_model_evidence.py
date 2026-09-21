import json
from pathlib import Path


def read(name):return json.loads((Path('fan-out')/name).read_text())


collector=read('collector-result.json');adapters=read('model-adapters-collector.json')
dqn=read('dqn-smoke.json');isolation=read('job-isolation.json')
for kind in ('DQN','PPO'):
    result=collector[kind];assert result['parameter_delta']>0 and result['transitions']==448
    rows=read('collector-'+kind+'.json')
    assert len({r['world_uuid'] for r in rows})==2
    assert all(r['episode_id'] and r['job_id']=='collector-proof' for r in rows)
assert dqn['loaded_actions']==100 and dqn['finite_gradients'] and dqn['parameter_delta']>0
assert {r['adapter'] for r in adapters}=={'PPO','custom_reinforce'}
assert all(r['loaded_actions']==100 and r['parameter_delta']>0 and r['loaded_training_tags']>0 for r in adapters)
assert isolation['result']=='PASS' and isolation['workers_stopped']
delayed=[r for r in isolation['transitions'] if r['phase']=='A_inference_delay']
assert len(delayed)==isolation['B_counts']['A_inference_delay']==32
assert all(r['job_id']=='isolation-B' and r['episode_id'] and r['tick_end']-r['tick_start']==10 for r in delayed)
result=dict(status='PASS',type='existing native evidence review; no new model training',
    criteria={'43.1':collector,'43.2':dict(dqn=dqn,adapters=adapters),
              '43.3':dict(delay_samples=len(delayed),counts=isolation['B_counts'])})
Path('fan-out/model-acceptance-review.json').write_text(json.dumps(result,indent=2))
print('MODEL_THREE_CRITERIA_EVIDENCE_REVIEW_PASS')
