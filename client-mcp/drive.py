#!/usr/bin/env python3
import asyncio,gzip,json,os,sys,time
from mcp import ClientSession,StdioServerParameters
from mcp.client.stdio import stdio_client
from lab.rpc import Client

ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOG=os.environ.get('MCP_EVIDENCE_LOG',os.path.join(ROOT,'evidence/mcp/transcript.jsonl.gz'))

def emit(kind,payload):
    row={'wall_time':time.time(),'kind':kind,'payload':payload}
    with gzip.open(LOG,'at',encoding='utf-8') as f:f.write(json.dumps(row,separators=(',',':'))+'\n')
    print(json.dumps(row,separators=(',',':')))

def rpc(method,args):
    c=Client('b')
    try:r=c.call(method,**args)
    except Exception as e:r={'exception':type(e).__name__,'message':str(e)}
    finally:c.close()
    emit('rpc',{'method':method,'arguments':args,'result':r})

async def mcp(op,args):
    env=dict(os.environ);env['RL_INSTANCE']='b'
    p=StdioServerParameters(command='./run-python',args=['-m','lab.mcp_server'],env=env,cwd=ROOT)
    async with stdio_client(p) as io:
      async with ClientSession(*io) as s:
        await s.initialize()
        if op=='list_tools':
          out=(await s.list_tools()).model_dump(mode='json')
        else:
          out=(await s.call_tool(op,args)).model_dump(mode='json')
    emit('mcp',{'tool':op,'arguments':args,'result':out})

if __name__=='__main__':
    os.makedirs(os.path.dirname(LOG),exist_ok=True)
    if sys.argv[1]=='note':emit('model',json.loads(sys.argv[2]))
    elif sys.argv[1]=='prompt-stdin':emit('model_prompt',{'text':sys.stdin.read()})
    elif sys.argv[1]=='rpc':rpc(sys.argv[2],json.loads(sys.argv[3]))
    else:asyncio.run(mcp(sys.argv[1],json.loads(sys.argv[2]) if len(sys.argv)>2 else {}))
