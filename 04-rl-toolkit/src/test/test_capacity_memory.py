from mc_rl.capacity_memory import memory_report


def sample(at,swap=0,oom=0):
    return dict(at=at,processes={'world':dict(rss=100)},ram_used=40,ram_total=100,
        swap_written=swap,oom_kill=oom)


def test_swap_amendment_preserves_other_gates():
    config=dict(warmup_seconds=300,measurement_seconds=1800,
        maximum_ram_fraction=.9,maximum_rss_growth=1.05)
    rows=[sample(0),sample(300),sample(1500),sample(2100,4096)]
    assert not memory_report(config,rows)[1]
    config['swap_acceptable']=True
    report,passed=memory_report(config,rows)
    assert passed and report['swap_written_delta']==4096
    rows[-1]['oom_kill']=1
    assert not memory_report(config,rows)[1]
    rows[-1]['oom_kill']=0;rows[-1]['ram_used']=95
    assert not memory_report(config,rows)[1]
    assert not memory_report(config,[])[1]
