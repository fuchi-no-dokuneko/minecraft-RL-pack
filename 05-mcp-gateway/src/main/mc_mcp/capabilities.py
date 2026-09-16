import asyncio
from typing import Annotated
from pydantic import WithJsonSchema
from jsonschema import Draft202012Validator, ValidationError
from mc_contracts.catalog import catalog
from mc_contracts.models import ActionFrame, Step
from .camera_tools import camera_tool
from .world_tools import world_tool


def action_tool(client, capability):
    schema=capability["input_schema"]
    validator=Draft202012Validator(schema)

    async def invoke(world_uuid: str, incarnation: int, episode_id: str,
                     env_session_id: str, actor_uuid: str, actor_session_id: str,
                     expected_tick: int, args: dict, request_id: str, n_ticks: int = 1) -> dict:
        try:
            validator.validate(args)
        except ValidationError as error:
            return dict(code="CONFIG_INVALID",reason=error.message,actual_ticks=0)
        world=dict(world_uuid=world_uuid,incarnation=incarnation,episode_id=episode_id)
        frame=dict(actor_uuid=actor_uuid,actor_session_id=actor_session_id)
        action=capability["action_type"]
        if action in {"move","look"}:frame[action]=args
        else:frame["operation"]=dict(action_type=action,args=args)
        step=Step(expected_tick=expected_tick,n_ticks=n_ticks,actions=[ActionFrame(**frame)])
        return await asyncio.to_thread(client.call,world,"Step",step.model_dump(exclude_none=True),env_session_id,request_id)

    invoke.__annotations__["args"]=Annotated[dict,WithJsonSchema(schema)]
    return invoke


def register(mcp,client):
    for entry in catalog():
        if entry.get('requires_environment'):
            mcp.add_tool(world_tool(client,entry),name=entry['capability_id'].replace('.','_'),description=entry['description'])
        if entry['handler'] in {'SetCamera','GetCameras','GetDamageLedger'}:
            mcp.add_tool(camera_tool(client,entry),name=entry['capability_id'].replace('.','_'),description=entry['description'])
        if entry["handler"]=="ActorAction":
            mcp.add_tool(action_tool(client,entry),name=entry["capability_id"].replace(".","_"),
                         description=entry["description"]+" Holds world and actor sessions; uses shared Step.")

    @mcp.tool()
    async def get_capabilities(world_uuid: str) -> dict:
        """Read the world's active capability schemas, modules and effective settings."""
        worlds=await asyncio.to_thread(client.worlds)
        world=next(w for w in worlds if w["world_uuid"]==world_uuid)
        return await asyncio.to_thread(client.call,world,"GetCapabilities")
