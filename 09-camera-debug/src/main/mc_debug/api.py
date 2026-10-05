from copy import deepcopy
from fastapi.responses import JSONResponse
from mc_platform.world_views import listing
from mc_contracts.errors import DomainError


def snapshot(registry, control, world_uuid, incarnation, episode_id, tick):
    try:registry.get(world_uuid)
    except DomainError as error:return error.result()
    value = next(w for w in listing(registry, control.sessions)
                 if w['world_uuid'] == world_uuid)
    expected = (incarnation, episode_id, tick)
    actual = tuple(value.get(k) for k in ('incarnation', 'episode_id', 'tick'))
    if expected != actual:
        return dict(code='DEBUG_VIEW_PENDING', expected=expected, actual=actual)
    task = control.evaluators.get(world_uuid)
    key = (world_uuid, incarnation, episode_id)
    reward = dict(available=False, cumulative=None, scope='evaluated_steps')
    if task is not None and task.initialized and task.episode == key:
        reward.update(available=True, cumulative=task.total_reward,
                      last=deepcopy(task.last_reward), steps=task.reward_steps)
    return dict(code='OK', observation=deepcopy(value), reward=reward)


def install(app, registry, control):
    @app.get('/api/debug/worlds/{world_uuid}')
    async def read(world_uuid: str, incarnation: int, episode_id: str, tick: int):
        result = snapshot(registry, control, world_uuid, incarnation, episode_id, tick)
        return JSONResponse(result, status_code=200 if result['code']=='OK' else 409)
