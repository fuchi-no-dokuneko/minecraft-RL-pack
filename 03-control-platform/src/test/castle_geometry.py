import json,math
from pathlib import Path

REGION=dict(dimension_id='minecraft:overworld',xmin=-16,ymin=58,zmin=-16,xmax=16,ymax=77,zmax=16)


def capture(t,label):
    args=dict(region=REGION,fields=['blocks'],required_fields=['blocks'],expected_tick=t.world['tick'],page_size=256)
    rows={};first=None;pages=0;path=Path('fan-out/castle-'+label+'-pages.jsonl')
    with path.open('w') as stream:
        while True:
            page=t.client.call(t.world,'GetRegionSnapshot',args,t.env)
            stream.write(json.dumps(dict(operation='GetRegionSnapshot',args=args,result=page))+'\n')
            assert page['code']=='OK' and page['coverage']['blocks']=='COMPLETE',page
            if first is None:first=page
            assert all(page[k]==first[k] for k in ('snapshot_id','world_uuid','incarnation','episode_id','tick','region','total_records'))
            assert page['tick']==t.world['tick'] and page['world_uuid']==t.world['world_uuid']
            for row in page['records']:
                pos=tuple(row['position']);assert row['kind']=='block' and pos not in rows
                rows[pos]=row['state']
            pages+=1
            if page.get('next_cursor') is None:break
            args=dict(snapshot_id=first['snapshot_id'],cursor=page['next_cursor'],page_size=256)
    assert len(rows)==first['total_records']==32*32*19
    meta={k:first[k] for k in ('snapshot_id','world_uuid','incarnation','episode_id','tick','region','total_records')}
    meta.update(pages=pages,evidence=str(path));return rows,meta


def foundation(rows):
    counts={}
    for y in range(58,64):
        layer=[s for (x,by,z),s in rows.items() if by==y]
        expected='minecraft:bedrock' if y==58 else 'minecraft:stone'
        assert len(layer)==1024 and all(s['block_id']==expected for s in layer)
        counts[str(y)]=dict(block=expected,count=len(layer))
    return counts


def template(rows,structure,value):
    assert value['template_id']=='castle_smoke'
    assert value['placement_origin']==[0,64,0] and value['ground_y']==64
    bounds=value['world_bounds'];assert bounds['dimension_id']=='minecraft:overworld'
    for i,axis in enumerate('xyz'):
        assert bounds[axis+'min']==min(p[i] for p in structure)
        assert bounds[axis+'max']==max(p[i] for p in structure)+1
    for key in ('entrance','center'):
        x,y,z=map(math.floor,value[key]);assert y==64
        assert all(rows[x,y+dy,z]['block_id']=='minecraft:air' for dy in (0,1))
    assert value['structure_count']==len(structure)
    return value
