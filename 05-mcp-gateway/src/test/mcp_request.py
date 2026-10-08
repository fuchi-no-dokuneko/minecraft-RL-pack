"""Build an explicit envelope once; keep the returned arguments for retries."""
import json
from uuid import uuid4

CONTROL={'acquire_environment','acquire_actor','reset_world','transfer_actor',
         'release_actor','release_environment'}


async def request_args(session,name,args):
    args=dict(args)
    if name in CONTROL:
        if not {'incarnation','episode_id'}<=args.keys():
            reply=await session.call_tool('list_worlds',{})
            assert not reply.isError,reply
            world=next(w for w in json.loads(reply.content[0].text)['worlds'] if w['world_uuid']==args['world_uuid'])
            for field in ('incarnation','episode_id'):args.setdefault(field,world[field])
        args.setdefault('request_id',str(uuid4()))
    return args
