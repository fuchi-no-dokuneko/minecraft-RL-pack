from mc_contracts.models import ActionFrame


def action_event(events,world,env,frame,request,start,position):
    rows=[e for e in events if e['event_type']=='ACTOR_ACTION' and e['payload']['request_id']==request]
    assert len(rows)==1,rows
    event=rows[0];p=event['payload']
    assert event['world_uuid']==world['world_uuid'] and event['episode_id']==world['episode_id']
    assert event['incarnation']==world['incarnation'] and event['tick']==start+1
    assert ActionFrame(**p['frame'])==ActionFrame(**frame) and p['env_session_id']==env
    assert p['game_thread'] is True and p['thread_name']=='Server thread'
    assert p['applied_tick']==event['tick'] and p['position_before']==position
    return event
