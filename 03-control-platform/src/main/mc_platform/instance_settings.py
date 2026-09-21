from mc_contracts.errors import DomainError


def validate(previous,changes=None):
    defaults=dict(view_distance=2,simulation_distance=2)
    if not isinstance(previous,dict) or not set(previous)<=defaults.keys():
        raise DomainError('CONFIG_INVALID',field='instance_settings')
    value=dict(defaults,**previous)
    if changes is not None:
        if not isinstance(changes,dict) or not set(changes)<=defaults.keys():
            raise DomainError('CONFIG_INVALID',field='instance_settings')
        value.update(changes)
    for key,number in value.items():
        if type(number) is not int or not 2<=number<=32:
            raise DomainError('CONFIG_INVALID',field=key,minimum=2,maximum=32)
    return value
