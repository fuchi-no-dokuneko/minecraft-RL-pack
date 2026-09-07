import gzip,json,time
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from lab.rpc import Client
from lab.reset import reset
from lab.parallel_env import MinecraftEnv
from lab.process_state import read_process,status

records=[];b=Client('b');state=b.call('InitScenario',data={'seed':712367});assert state['ok']
b.call('SetSpawnConfig',expected_tick=state['tick'],data={'scope':'global','frequency':0})
state=b.call('Step',expected_tick=state['tick'],ticks=3);assert state['ok']
actors=state['data']['actors'];tick=state['tick']
def b_step(phase):
    global tick
    reply=b.call('Step',expected_tick=tick,ticks=1)
    assert reply['ok'] and reply['tick']==tick+1,reply
    assert reply['data']['actors']==actors
    tick=reply['tick'];records.append({'phase':phase,'b':reply})
def recover(phase):
    with ThreadPoolExecutor(1) as pool:
        future=pool.submit(reset,'a')
        while not future.done():b_step(phase);time.sleep(.05)
        records.append({'phase':phase,'recovered':future.result()})
    b_step(phase+'-ready')
def environment():
    env=MinecraftEnv('a',reset_mode='soft');env.reset(seed=712367);return env
def truncated(env,reason):
    result=env.step({a:0 for a in env.agents})
    assert all(result[3].values()) and not any(result[2].values()),result
    assert all(v['truncation_reason']==reason for v in result[4].values())
    records.append({'phase':reason,'terminated':result[2],'truncated':result[3],'info':result[4]})
try:
    recover('cold-reset')
    env=environment();process=read_process('a');process.kill();process.wait(timeout=10)
    truncated(env,'UNAVAILABLE');env.close();b_step('a-crash');recover('crash-recovery')
    env=environment();process=read_process('a');process.suspend()
    try:
        env.client.timeout=.2;truncated(env,'DEADLINE_EXCEEDED');b_step('a-rpc-timeout')
    finally:process.resume();env.close()
    recover('timeout-recovery')
    result={'pass':True,'b_steps':len([r for r in records if 'b' in r]),'a':status('a'),'b':status('b')}
finally:
    b.close();root=Path('evidence/episodes');root.mkdir(exist_ok=True)
    with gzip.open(root/f'isolation-{time.time_ns()}.json.gz','wt') as f:json.dump(records,f)
(root/f'isolation-result-{time.time_ns()}.json').write_text(json.dumps(result,indent=2));print(json.dumps(result))
