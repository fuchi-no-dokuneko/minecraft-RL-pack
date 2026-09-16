import os
from .mcp_transport import ActorMCP
from .rpc import Client

mcp=ActorMCP('Minecraft Actor Control')

def invoke(method, **args):
    client=Client(os.environ.get('RL_INSTANCE','a'))
    try:
        return client.call(method,**args)
    finally:
        client.close()

@mcp.tool()
def observe_actor(actor_id:str)->dict:
    """Observe a live Fabric Actor and the server tick."""
    return invoke('Observe',actor_id=actor_id)

def act(actor_id,lease,sequence,episode_id,expected_tick,kind,**extra):
    return invoke('SubmitAction',episode_id=episode_id,expected_tick=expected_tick,
      action=dict(actor_id=actor_id,lease=lease,sequence=sequence,kind=kind,**extra))

@mcp.tool()
def move_actor(actor_id:str,lease:str,sequence:int,episode_id:str,
               expected_tick:int,dx:float,dz:float)->dict:
    """Queue bounded movement; execution waits for the next world step."""
    return act(actor_id,lease,sequence,episode_id,expected_tick,'move',dx=dx,dz=dz)

@mcp.tool()
def attack_target(actor_id:str,lease:str,sequence:int,episode_id:str,
                  expected_tick:int,target_id:str)->dict:
    """Request melee attack using server range and cooldown checks."""
    return act(actor_id,lease,sequence,episode_id,expected_tick,'attack',target_id=target_id)

@mcp.tool()
def use_ability(actor_id:str,lease:str,sequence:int,episode_id:str,
                expected_tick:int,ability:str,target_id:str='')->dict:
    """Request an Actor capability with server ownership and resource checks."""
    return act(actor_id,lease,sequence,episode_id,expected_tick,'ability',
      ability=ability,target_id=target_id)

if __name__=='__main__':
    mcp.run(transport='stdio')
