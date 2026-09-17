def configure(session,value):
    args=dict(value['camera'],camera_id='uat')
    result=session.call('SetCamera',args)
    session.camera_receipt=dict(input_id=value['input_id'],code=result['code'],
        applied_tick=result.get('applied_tick'),view=result.get('view'))
