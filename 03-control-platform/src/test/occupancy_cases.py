import math


def cells(row,key):return set(map(tuple,row[key]))


def baseline(row):
    assert row['denominator']==100 and row['current_count']==2 and row['visited_count']==2,row
    assert row['current_score']==row['visited_score']==.02 and row['new_cells']==0,row
    assert cells(row,'current_cells')==cells(row,'visited_cells')=={(-5,-13),(2,-13)},row


def explore(t):
    baseline(t.reset_scene())
    for count in range(1,121):
        t.go(1,1);row=t.row()
        if row['visited_count']>=5:break
    assert row['visited_count']==5,row
    initial=t.reset_scene();baseline(initial)
    transition=t.go(count,1);travelled=t.row()
    assert travelled['new_cells']==3 and travelled['visited_score']==.05,travelled
    assert cells(travelled,'visited_cells')=={(-5,-13),(-4,-13),(-3,-13),(-2,-13),(2,-13)},travelled
    assert transition['new_cells']==3 and transition['reward']==.03,transition['reward_terms']
    for target,direction in [(-4,-1),(-2,1)]:
        for _ in range(100):
            if math.floor(t.walking()['position'][0])==target:break
            result=t.go(1,direction);assert result['new_cells']==0 and result['reward']==0
        else:raise AssertionError(('REVISIT_NOT_REACHED',target))
    t.go(20);rest=t.row();assert rest['new_cells']==0 and rest['visited_count']==5,rest
    return dict(calibration_ticks=count,baseline=initial,travelled=travelled,revisited=rest,
        reward=transition['reward'],reward_terms=transition['reward_terms'])


def death_reset(t):
    before=t.row()
    for _ in range(8):
        if t.walking()['life_state']=='DEAD':break
        t.go(100)
    assert t.walking()['life_state']=='DEAD',t.walking()['health']
    after=t.row()
    assert after['current_count']==1 and after['current_score']==.01,after
    assert cells(after,'visited_cells')==cells(before,'visited_cells') and after['visited_score']==.05,after
    initial=t.reset_scene();baseline(initial)
    return dict(before=before,after=after,reset=initial)
