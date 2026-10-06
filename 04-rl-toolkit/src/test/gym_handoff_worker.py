import json,os,sys,time
from pathlib import Path
from mc_rl.env import CastleEnv
from mc_rl.transitions import collect_step

ticket=json.loads(Path(sys.argv[1]).read_text());report={'stages':[]}
current=ticket
for controller in ('gym-handoff','deployed-policy'):
    env=CastleEnv(ticket['world_uuid'],job_id=controller)
    try:
        if controller=='gym-handoff':
            for episode,lease,reason in [('old-episode',current['actor_session_id'],'STALE_EPISODE'),
                                  (current['episode_id'],ticket['old_actor_session_id'],'CONTROL_CONFLICT')]:
                try:env.resume_episode(current['actor_uuid'],lease,episode_id=episode)
                except RuntimeError as error:
                    assert reason in str(error)
                    report.setdefault('rejected',[]).append(str(error))
                else:raise AssertionError('Stale handoff accepted')
                assert not env.leases
        obs,info=env.resume_episode(current['actor_uuid'],current['actor_session_id'],
            episode_id=current['episode_id'],seed=current['episode_seed'])
        assert info['tick']==current['tick'] and env.observation_space.contains(obs)
        before=set(map(tuple,env.world['visited_cells']))
        assert set(map(tuple,current['visited_cells']))==before
        if controller=='gym-handoff':
            stale=env.client.call(env.world,'Step',dict(expected_tick=info['tick'],n_ticks=10,actions=[]),ticket['old_env_session_id'])
            assert stale['code']=='CONTROL_CONFLICT'
            report['old_environment']=stale;action=2
        else:
            from mc_rl.models import SB3Adapter
            model=SB3Adapter.load(os.environ.get('MC_UAT_MODEL','fan-out/castle-policy'),env)
            action=int(model.predict(obs))
        obs,reward,terminated,truncated,result=collect_step(env,action)
        after=set(map(tuple,env.world['visited_cells']))
        assert before<=after and reward==.01*len(after-before)
        assert not terminated and not truncated and env.world['episode_id']==ticket['episode_id']
        assert result['tick_start']==info['tick'] and result['tick_end']==info['tick']+10
        assert int(result['event_cursor'])>=int(current['event_cursor'])
        report['stages'].append(dict(controller=controller,action=action,observation=obs.tolist(),
            transition=env.last_transition,prior_tick=info['tick']))
        time.sleep(float(os.environ.get('MC_UAT_PAUSE','0')))
        next_controller='deployed-policy' if controller=='gym-handoff' else 'mcp-return'
        visited=env.world['visited_cells'];current=env.handoff(next_controller)
        current['visited_cells']=visited
    finally:env.close()
report['ticket']=current
Path(sys.argv[2]).write_text(json.dumps(report,indent=2))
print('GYM_DEPLOYED_HANDOFF_NO_RESET_PASS')
