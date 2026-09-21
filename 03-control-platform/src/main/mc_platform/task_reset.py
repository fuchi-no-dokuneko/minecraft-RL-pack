from mc_contracts.errors import DomainError
from mc_contracts.task import StopSpec,TaskDefinition


def prepare(world,args):
    previous={} if 'scene' in args else world.info.get('task_definition',{})
    task=TaskDefinition.model_validate(args.get('task_definition',previous))
    if 'stop_spec' in args:
        stop=StopSpec.model_validate(args['stop_spec'])
        if 'task_definition' in args and stop!=task.stop_spec:
            raise DomainError('CONFIG_INVALID',actual_ticks=0,reason='Conflicting task_definition and stop_spec')
        task=task.model_copy(update={'stop_spec':stop})
    return dict(args,task_definition=task.model_dump(mode='json',exclude_none=True),
                stop_spec=task.stop_spec.model_dump(mode='json',exclude_none=True))
