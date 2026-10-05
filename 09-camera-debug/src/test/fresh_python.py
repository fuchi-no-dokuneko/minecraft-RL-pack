import json,os
from pathlib import Path
import subprocess


def python_build(root,target,out,run):
    uv=root/'.local-tool/bin/uv'
    apps={'01-contracts-sdk':'mc_contracts','03-control-platform':'mc_platform',
        '04-rl-toolkit':'mc_rl','05-mcp-gateway':'mc_mcp','06-camera-runtime':'mc_camera',
        '08-jev-adapter':'mc_jev','09-camera-debug':'mc_debug'}
    probe="import importlib.metadata as m,json;print(json.dumps(sorted((d.metadata['Name'],d.version) for d in m.distributions())))"
    for app,module in apps.items():
        prior=root/app/'.local-tool-app/venv/bin/python'
        if not prior.exists():prior=root/'03-control-platform/.local-tool-app/venv/bin/python'
        packages=json.loads(subprocess.check_output([prior,'-c',probe],text=True))
        packages=[(n,v) for n,v in packages if not n.lower().startswith('mc-')]
        pins=out/(app+'-requirements.txt');pins.write_text(''.join(n+'=='+v+'\n' for n,v in packages))
        venv=target/app/'.local-tool-app/venv';python=venv/'bin/python'
        run(app+'-venv',[uv,'venv','--allow-existing','--python','python3',venv])
        indexes=['--extra-index-url','https://download.pytorch.org/whl/cpu','--index-strategy','unsafe-best-match'] if app=='04-rl-toolkit' else []
        offline=[] if os.environ.get('MC_FRESH_NETWORK')=='1' else ['--offline']
        run(app+'-dependencies',[uv,'pip','install',*offline,'--python',python,'-r',pins,*indexes])
        projects=[target/'01-contracts-sdk'] if app=='01-contracts-sdk' else [target/'01-contracts-sdk',target/app]
        if app=='03-control-platform':projects.append(target/'09-camera-debug')
        local=[part for project in projects for part in ('-e',project)]
        run(app+'-install',[uv,'pip','install','--offline','--python',python,'--no-deps',*local])
        run(app+'-import',[python,'-c',f'import {module};print({module}.__file__)'])
    generated=target/'01-contracts-sdk/.local-tool-app/generated';generated.mkdir(exist_ok=True)
    run('protobuf',[target/'01-contracts-sdk/.local-tool-app/venv/bin/python','-m','grpc_tools.protoc',
        '-I',target/'01-contracts-sdk/src/main/proto','--python_out='+str(generated),
        '--grpc_python_out='+str(generated),target/'01-contracts-sdk/src/main/proto/mcwire/world.proto'])
