"""Reconcile durable episode generations even after platform process loss."""
from types import SimpleNamespace
from mc_contracts.errors import DomainError


def validate(episodes,identity):
    latest=episodes.generations.get(identity.world_uuid,0)
    if identity.incarnation<latest:
        raise DomainError('CONTROL_CONFLICT',reason='incarnation precedes durable generation',
            incarnation=latest)


def supersede(registry,world):
    for item in list(registry.episodes.items.values()):
        if (item['world_uuid']==world.world_uuid and item['incarnation']<world.incarnation
                and item['status']=='RUNNING'):
            previous=SimpleNamespace(world_uuid=world.world_uuid,incarnation=item['incarnation'],
                info=dict(episode_id=item['episode_id'],tick=item['tick']))
            registry.episodes.abort(registry,previous,'INCARNATION_REPLACED')
