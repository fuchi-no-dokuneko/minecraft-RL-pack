from mcp_request import request_args
import asyncio
import json
from pathlib import Path
from uuid import uuid4
import httpx
from mcp import ClientSession
from mcp.client.streamable_http import streamablehttp_client

trace = []


async def main():
    def factory(**kwargs):
        return httpx.AsyncClient(**kwargs, verify=False, trust_env=False, follow_redirects=True)
    async with streamablehttp_client("https://127.0.0.1:8444/mcp", httpx_client_factory=factory) as streams:
        async with ClientSession(streams[0], streams[1]) as session:
            await session.initialize()

            async def call(name, args, code="OK"):
                args=await request_args(session,name,args)
                result = await session.call_tool(name, args)
                assert not result.isError, result
                value = json.loads(result.content[0].text)
                trace.append(dict(tool=name, args=args, result=value))
                assert value.get("code", "OK") == code, value
                return value

            worlds = (await call("list_worlds", {}))["worlds"]
            wid = json.loads(Path("02-minecraft-runtime/data/b/instance.json").read_text())["world_uuid"]
            world = next(w for w in worlds if w["world_uuid"] == wid)
            env = (await call("acquire_environment", dict(world_uuid=wid, job_id="mcp-handoff")))["env_session_id"]
            base = dict(world_uuid=wid, env_session_id=env)
            world.update((await call("reset_world", dict(base, seed=11)))["observation"])
            actor = world["actors"][0]
            old = (await call("acquire_actor", dict(base, actor_uuid=actor["actor_uuid"], controller_id="mcp")))["actor_session_id"]
            frame = dict(actor_uuid=actor["actor_uuid"], actor_session_id=old, move=dict(world_dx=0, world_dz=1))
            args = dict(base, episode_id=world["episode_id"], incarnation=world["incarnation"], expected_tick=0,
                        n_ticks=10, actions=[frame], request_id=str(uuid4()))
            result = await call("step_world", args)
            assert result["tick_end"] == 10
            assert result["observation"]["actors"][0]["position"][2] > actor["position"][2]
            new = (await call("transfer_actor", dict(base, actor_uuid=actor["actor_uuid"],
                actor_session_id=old, next_controller_id="rl")))["actor_session_id"]
            args.update(expected_tick=10, request_id=str(uuid4()))
            await call("step_world", args, "CONTROL_CONFLICT")
            frame["actor_session_id"] = new
            args["request_id"] = str(uuid4())
            assert (await call("step_world", args))["tick_end"] == 20
            await call("release_actor", dict(base, actor_uuid=actor["actor_uuid"], actor_session_id=new))
            await call("release_environment", base)
            print("MCP_REAL_MOVE_HANDOFF_PASS")


try:
    asyncio.run(main())
finally:
    Path("fan-out/mcp-handoff.json").write_text(json.dumps(trace, indent=2))
