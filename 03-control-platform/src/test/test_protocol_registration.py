import asyncio
from types import SimpleNamespace as NS
import pytest
import grpc
from mc_contracts.protocol import identity
from mc_contracts.wire import packet
from mc_platform.link import Link
from mc_platform.state import Registry


@pytest.mark.parametrize('contract',[None,dict(version=99,schema_sha256='old'),
    dict(version=1,schema_sha256='different')])
def test_rejects_incompatible_driver_before_registry_mutation(contract):
    async def run():
        registry=Registry();aborts=[]
        async def abort(code,details):
            aborts.append((code,details));raise RuntimeError(details)
        async def source():
            yield packet('register','',dict(ready=True,episode_id='e',contract=contract),
                world_uuid='w',incarnation=1)
            yield packet('heartbeat','',{},world_uuid='w',incarnation=1)
            await asyncio.sleep(10)
        stream=Link(registry).Connect(source(),NS(abort=abort))
        try:
            with pytest.raises(RuntimeError,match='PROTOCOL_MISMATCH'):await anext(stream)
            assert not registry.worlds and not registry.events
            assert aborts[0][0]==grpc.StatusCode.FAILED_PRECONDITION
        finally:await stream.aclose();await registry.close()
    asyncio.run(run())


def test_manifest_matches_wire_and_capability_sources():
    import runpy
    from pathlib import Path
    manifest=Path(__file__).resolve().parents[3]/'01-contracts-sdk/protocol_manifest.py'
    assert runpy.run_path(str(manifest))['identity']()==identity()
