from copy import deepcopy


def metadata(result):
    if not result or result['code'] != 'OK':
        raise RuntimeError('No valid completed transition; discard sample')
    observation = result['observation']
    keys = ('world_uuid', 'incarnation', 'episode_id', 'snapshot_id')
    tag = {key: observation[key] for key in keys}
    tag.update({key: result[key] for key in (
        'job_id', 'request_id', 'episode_seed', 'tick_start', 'tick_end',
        'event_cursor', 'terminated', 'truncated', 'end_reason')})
    if tag['tick_end'] != observation['tick']:
        raise RuntimeError('Transition snapshot tick mismatch; discard sample')
    return tag


def attach(info, tag):
    for key in ('tick_start', 'tick_end', 'end_reason'):
        if info[key] != tag[key]:
            raise RuntimeError('Transition provenance mismatch; discard sample')
    info.update(deepcopy(tag))
    info['provenance'] = deepcopy(tag)
    return info


def collect_step(env, action):
    """Complete Gym transition plus its real operational identity."""
    obs, reward, terminated, truncated, info = env.step(action)
    return obs, reward, terminated, truncated, attach(info, env.transition_metadata())


def collect_infos(env, infos):
    tags = env.env_method('transition_metadata')
    for info, tag in zip(infos, tags, strict=True):
        attach(info, tag)
    return infos
