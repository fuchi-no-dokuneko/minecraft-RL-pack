import sqlite3
from mc_platform.history import History
from mc_platform.history_retention import retain


def test_legacy_history_migration_preserves_keys_and_bounds_scan(tmp_path):
    path=tmp_path/'legacy.sqlite3';db=sqlite3.connect(path)
    db.execute('CREATE TABLE operations (world TEXT,incarnation INTEGER,request TEXT,result BLOB, '
        'PRIMARY KEY(world,incarnation,request))')
    db.executemany('INSERT INTO operations VALUES (?,?,?,?)',
        [('a',2,str(i),b'') for i in range(20000)]+[('a',1,'pending',None)])
    db.commit();db.close();h=History(path,result_limit=4)
    for i in range(12):
        key=('a',2,'recent'+str(i));h.begin(key);h.finish(key,dict(code='OK',tick=i))
    key=('b',1,'other');h.begin(key);h.finish(key,dict(code='OK'))
    seen=[];h.db.set_trace_callback(seen.append)
    steps=[];h.db.set_progress_handler(lambda:steps.append(1) or 0,1000)
    changed=retain(h.db,'a',2,4)
    h.db.set_progress_handler(None,0);h.db.set_trace_callback(None)
    assert changed==dict(retired=0,expired=8)
    assert len(steps)<100,'Retention traversed historical tombstones'
    assert any('INDEXED BY operations_full_results' in q for q in seen)
    assert any('INDEXED BY operations_completed_incarnation' in q for q in seen)
    assert h.get(('a',2,'0'))['code']=='STALE_REQUEST'
    assert h.get(('a',1,'pending'))['code']=='OUTCOME_UNKNOWN'
    assert h.get(('a',2,'recent11'))==dict(code='OK',tick=11)
    assert h.get(('b',1,'other'))==dict(code='OK')
