def record_receipt(session,value,frame,result):
    session.receipt=dict(input_id=value.get('input_id'),code=result['code'],
        applied_tick=result.get('tick_end',result.get('applied_tick',session.world['tick'])),
        request_id=result.get('request_id'),episode_id=session.world['episode_id'],
        actual_ticks=result.get('actual_ticks'),end_reason=result.get('end_reason',''),
        reward=result.get('reward'),reward_terms=result.get('reward_terms'))
    if result['code']!='OK':session.feedback=result['code']
    elif result.get('end_reason'):
        session.feedback=f'{result["end_reason"]} | reward {result.get("reward",0):.2f} | ticks {result["actual_ticks"]}'
    elif 'operation' in frame:
        session.feedback=frame['operation']['action_type']+': '+result['code']
