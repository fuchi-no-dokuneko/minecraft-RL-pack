import json
from pathlib import Path


def read(client,world,env,label):
    args=dict(page_size=256);items=[];first=None;pages=0
    path=Path('fan-out/storage-kinds')/(label+'.jsonl')
    with path.open('w') as stream:
        while True:
            result=client.call(world,'GetStorage',args,env)
            stream.write(json.dumps(dict(args=args,result=result))+'\n')
            assert result['code']=='OK',result
            if first is None:first=result
            for key in ('world_uuid','incarnation','episode_id','tick','snapshot_id','shared_storage_id','total_items','enabled'):
                assert result[key]==first[key]
            items.extend(result['items']);pages+=1
            if result['next_cursor'] is None:break
            args=dict(snapshot_id=first['snapshot_id'],cursor=result['next_cursor'],page_size=256)
    assert len(items)==first['total_items']
    ids=[i['item_id'] for i in items];assert len(set(ids))==len(ids)
    meta={k:v for k,v in first.items() if k not in ('items','request_id','cursor','next_cursor')}
    meta.update(pages=pages,distinct_item_ids=len(set(ids)),evidence=str(path))
    return items,meta
