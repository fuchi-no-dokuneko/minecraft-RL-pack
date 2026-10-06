import math,time


def bounds(actor):
    x,y,z=map(math.floor,actor['position'])
    return dict(dimension_id=actor['dimension_id'],xmin=x-2,ymin=y-1,zmin=z-2,
        xmax=x+3,ymax=y+5,zmax=z+3)


def pages(t,region):
    fields=['blocks','living_entities','scheduled_updates','light','terrain']
    args=dict(region=region,fields=fields,page_size=17)
    deadline=time.monotonic()+15;pending=[];tick=t.world['tick']
    while True:
        try:first=t.call('GetRegionSnapshot',args)
        except AssertionError as error:
            value=error.args[0]
            if not isinstance(value,dict) or value.get('code')!='OBSERVATION_UNAVAILABLE':raise
            assert value['actual_ticks']==0
            pending.append(value);assert time.monotonic()<deadline,value
            time.sleep(.1);continue
        assert first['tick']==tick
        if all(first['coverage'][key]=='COMPLETE' for key in fields):break
        pending.append(t.call('GetRegionSnapshot',dict(snapshot_id=first['snapshot_id'],
            required_fields=fields),code='OBSERVATION_UNAVAILABLE'))
        assert time.monotonic()<deadline,first['gaps']
        time.sleep(.1)
    args=dict(snapshot_id=first['snapshot_id'],required_fields=fields,page_size=17)
    result=[];rows=[];first=None
    while True:
        value=t.call('GetRegionSnapshot',args);result.append(value)
        first=first or value
        for key in ('snapshot_id','tick','region','total_records','coverage'):
            assert value[key]==first[key],key
        rows.extend(value['records'])
        if value['next_cursor'] is None:break
        args=dict(snapshot_id=first['snapshot_id'],cursor=value['next_cursor'],page_size=17)
    assert len(rows)==first['total_records']
    assert all(first['coverage'][key]=='COMPLETE' for key in fields)
    return dict(pages=result,rows=rows,pending=pending)


def occupancy(t):
    region=dict(xmin=-16,ymin=0,zmin=-16,xmax=16,ymax=128,zmax=16)
    return {d:t.call('GetOccupancy',dict(region=dict(region,dimension_id='minecraft:'+d)))
        for d in ('overworld','the_nether')}
