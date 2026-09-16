import asyncio
from typing import Annotated
from pydantic import WithJsonSchema
from jsonschema import Draft202012Validator, ValidationError


def camera_tool(client, capability):
    schema=capability['input_schema']
    validator=Draft202012Validator(schema)

    async def invoke(world_uuid: str, incarnation: int, episode_id: str,
                     args: dict, request_id: str) -> dict:
        try:
            validator.validate(args)
        except ValidationError as error:
            return dict(code='CONFIG_INVALID',reason=error.message,actual_ticks=0)
        world=dict(world_uuid=world_uuid,incarnation=incarnation,episode_id=episode_id)
        return await asyncio.to_thread(client.call,world,capability['handler'],args,'',request_id)

    invoke.__annotations__['args']=Annotated[dict,WithJsonSchema(schema)]
    return invoke
