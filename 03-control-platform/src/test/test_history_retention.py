from mc_platform.history import History
from mc_platform.history_retention import retain


def fill(history,world,inc,count):
    for i in range(count):
        key=(world,inc,str(i));history.begin(key);history.finish(key,dict(code='OK',tick=i))


def test_expired_current_requests_remain_non_executable_after_reopen(tmp_path):
    path=tmp_path/'history.sqlite3';h=History(path,result_limit=2)
    fill(h,'a',1,5);h.begin(('a',1,'pending'))
    retain(h.db,'a',1,2)
    assert h.get(('a',1,'0'))['code']=='STALE_REQUEST'
    assert h.get(('a',1,'4'))==dict(code='OK',tick=4)
    assert h.get(('a',1,'pending'))['code']=='OUTCOME_UNKNOWN'
    h.db.close();h=History(path,result_limit=2)
    assert h.get(('a',1,'0'))['code']=='STALE_REQUEST'
    assert h.lookup('a','0')==dict(status='OUTCOME_UNKNOWN',reason='RESULT_EXPIRED')


def test_retirement_preserves_current_ids_pending_work_and_other_world():
    h=History(result_limit=2);fill(h,'a',1,5);h.begin(('a',1,'pending'))
    fill(h,'a',2,5);fill(h,'b',1,5)
    retain(h.db,'a',2,2)
    assert h.get(('a',1,'0')) is None
    assert h.get(('a',1,'pending'))['code']=='OUTCOME_UNKNOWN'
    assert h.get(('a',2,'0'))['code']=='STALE_REQUEST'
    assert h.get(('a',2,'4'))==dict(code='OK',tick=4)
    assert h.get(('b',1,'0'))==dict(code='OK',tick=0)


def test_finished_response_count_is_bounded_during_long_episode():
    from types import SimpleNamespace
    h=History(result_limit=8);world=SimpleNamespace(world_uuid='a',incarnation=1)
    for i in range(640):
        key=('a',1,str(i));h.begin(key);h.finish(key,dict(code='OK',tick=i));h.maintain(world)
    assert h.db.execute('SELECT count(*) FROM operations').fetchone()[0]==640
    assert h.db.execute('SELECT count(*) FROM operations WHERE length(result)>0').fetchone()[0]==8
    assert h.get(('a',1,'0'))['code']=='STALE_REQUEST'
