import json
from jsonschema import Draft202012Validator, ValidationError
from .models import AdapterError, Choice


def prepare(app, request, actor, capabilities):
    choices=request.choices
    if choices is None:
        rows=json.loads((app/'config/content-config/moves.json').read_text())
        choices=[Choice(**row) for row in rows]
    if len({c.name for c in choices})!=len(choices):raise AdapterError('CONFIG_INVALID', reason='Duplicate choice name')
    entries={v.get('action_type'):v for v in capabilities if v['handler']=='ActorAction'}
    for choice in choices:
        actions=[]
        for kind in ('move','look'):
            value=getattr(choice,kind)
            if value is not None:actions.append((kind,value.model_dump()))
        if choice.operation:actions.append((choice.operation.action_type,choice.operation.args))
        for kind,args in actions:
            entry=entries.get(kind)
            if entry is None:raise AdapterError('ACTION_UNSUPPORTED', action_type=kind)
            if actor['species'] not in entry['actor_kinds']:raise AdapterError('ACTOR_KIND_UNSUPPORTED')
            try:Draft202012Validator(entry['input_schema']).validate(args)
            except ValidationError as error:raise AdapterError('CONFIG_INVALID', reason=error.message) from None
    return choices


def tool_call(request, choice):
    frame=choice.model_dump(exclude={'name','description'},exclude_none=True)
    frame.update(actor_uuid=request.actor_uuid,actor_session_id=request.actor_session_id)
    arguments={k:getattr(request,k) for k in ('world_uuid','incarnation','episode_id','env_session_id',
        'request_id','expected_tick','n_ticks')}
    arguments.update(actions=[frame],game_type='game_act')
    return dict(name='step_world',arguments=arguments)
