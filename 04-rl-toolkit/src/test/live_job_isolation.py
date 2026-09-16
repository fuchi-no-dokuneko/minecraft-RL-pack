import json,time
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from collections import Counter
from mc_contracts.client import Client
from mc_rl.vector import WorldFactory,WorldVectorEnv
from isolation_fixture import DelayedFactory,sample,crash,restart


def main():
    instances={n:json.loads(Path(f'02-minecraft-runtime/data/{n}/instance.json').read_text()) for n in ['a','b']}
    marker=Path('04-rl-toolkit/data/slow-inference.json');marker.unlink(missing_ok=True)
    client=Client();groups=[];rows=[];report={}
    try:
        a=WorldVectorEnv([DelayedFactory(instances['a']['world_uuid'],'isolation-A',marker=str(marker.resolve()))]);groups.append(a)
        b=WorldVectorEnv([WorldFactory(instances['b']['world_uuid'],'isolation-B')]);groups.append(b)
        a.seed(11);b.seed(12);a.reset();b.reset()
        a.step_async([0]);deadline=time.monotonic()+10
        while not marker.exists():
            assert time.monotonic()<deadline
            time.sleep(.01)
        for _ in range(32):sample(b,'A_inference_delay',rows)
        assert not a.remotes[0].poll(), 'A delay ended before B sample sequence'
        world=client.wait_world(instances['a']['world_uuid'])
        assert client.call(world,'Observe')['observation']['tick']==0
        _,_,_,infos=a.step_wait();assert infos[0]['job_id']=='isolation-A'
        with ThreadPoolExecutor(max_workers=1) as pool:
            def resets():
                for _ in range(10):a.reset()
            future=pool.submit(resets)
            while not future.done():sample(b,'A_reset',rows)
            future.result()
        crash(instances['a']);a.step_async([0])
        for _ in range(32):sample(b,'A_crashed',rows)
        try:a.step_wait()
        except (EOFError,OSError,TimeoutError) as error:report['A_batch']=dict(sampling='discard',reason=type(error).__name__)
        else:raise AssertionError('crashed world yielded a transition')
        restarted,seconds=restart(client,b,rows)
        assert restarted['incarnation']==instances['a']['incarnation']+1
        report.update(result='PASS',B_counts=dict(Counter(r['phase'] for r in rows)),A_incarnation=restarted['incarnation'],restart_seconds=seconds)
        print(json.dumps(report),flush=True)
    except BaseException as error:
        report.update(result='FAIL',reason=str(error));raise
    finally:
        for group in groups:group.close()
        report['workers_stopped']=all(not p.is_alive() for g in groups for p in g.processes)
        client.close()
        Path('fan-out/job-isolation.json').write_text(json.dumps(dict(report,transitions=rows),indent=2))


if __name__=='__main__':main()
