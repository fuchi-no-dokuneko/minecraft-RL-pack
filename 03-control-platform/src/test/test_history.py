from mc_platform.history import History


def test_completed_retry_survives_process_reopen(tmp_path):
    path=tmp_path/"ops.sqlite3"
    h=History(path)
    key=("world",1,"request")
    h.begin(key)
    h.finish(key,{"code":"OK","actual_ticks":10})
    h.db.close()
    reopened=History(path)
    assert reopened.get(key)=={"code":"OK","actual_ticks":10}
    assert reopened.get(("world",2,"request")) is None
    assert reopened.lookup("world","request")["status"]=="COMPLETED"


def test_interrupted_request_is_unknown_not_reexecuted(tmp_path):
    path=tmp_path/"ops.sqlite3"
    h=History(path)
    h.begin(("world",1,"request"))
    h.db.close()
    reopened=History(path)
    assert reopened.get(("world",1,"request"))["code"]=="OUTCOME_UNKNOWN"
