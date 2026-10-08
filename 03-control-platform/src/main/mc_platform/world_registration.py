import grpc
from mc_contracts.errors import DomainError
from mc_contracts.protocol import validate_registration
from mc_contracts.wire import body


async def register(registry,first,context):
    if first.kind!='register':
        await context.abort(grpc.StatusCode.INVALID_ARGUMENT,'register first')
    try:
        info=body(first);validate_registration(info)
        previous=registry.worlds.get(first.identity.world_uuid)
        return previous,registry.register(first.identity,info)
    except DomainError as error:
        code=grpc.StatusCode.FAILED_PRECONDITION if error.code=='PROTOCOL_MISMATCH' else grpc.StatusCode.ALREADY_EXISTS
        await context.abort(code,error.code)
