"""Persistence failures never imply an already submitted operation rolled back."""
import logging,sqlite3
from .history_io import history_io

LOG=logging.getLogger(__name__)
IO_ERRORS=(OSError,sqlite3.Error)


def unavailable(key,value=None):
    result=dict(code='OUTCOME_UNKNOWN' if value is not None else 'WORLD_UNAVAILABLE',
        request_id=key[2],world_uuid=key[0],incarnation=key[1],sampling='discard',
        reason='OPERATION_RESULT_WRITE_FAILED' if value is not None else 'OPERATION_HISTORY_UNAVAILABLE')
    result['actual_ticks']=value.get('actual_ticks') if value is not None else 0
    for name in ('tick_start','tick_end','observation'):
        if value is not None and name in value:result[name]=value[name]
    return result


async def persist(control,key,value):
    if hasattr(control.registry,'flush'):
        try:await control.registry.flush(key[0])
        except IO_ERRORS:
            LOG.exception('Episode state persistence failed: %s',key)
            value=dict(unavailable(key,value),reason='EPISODE_STATE_WRITE_FAILED')
    try:await history_io(control.history,'finish',key,value)
    except IO_ERRORS:
        LOG.exception('Operation result persistence failed: %s',key)
        return unavailable(key,value)
    world=control.registry.worlds.get(key[0])
    if world:
        try:await history_io(control.history,'maintain',world)
        except IO_ERRORS:LOG.exception('History retention deferred: %s',key[0])
    return value
