"""Lock each installed Python environment separately, preserving exact versions."""
import json,os,subprocess,time
from pathlib import Path

root=Path.cwd();out=root/'fan-out/uat20261006-run/closure/python';out.mkdir(parents=True,exist_ok=True)
probe="import importlib.metadata as m,json;print(json.dumps(sorted((d.metadata['Name'],d.version) for d in m.distributions())))"
rows=[]
for app in ['01-contracts-sdk','03-control-platform','04-rl-toolkit','05-mcp-gateway',
            '06-camera-runtime','08-jev-adapter','09-camera-debug']:
    python=root/app/'.local-tool-app/venv/bin/python'
    if not python.exists():python=root/'03-control-platform/.local-tool-app/venv/bin/python'
    packages=json.loads(subprocess.check_output([python,'-c',probe],text=True))
    pins=[n+'=='+v for n,v in packages if not n.lower().startswith('mc-')]
    target=out/app;target.mkdir(exist_ok=True)
    text='[project]\nname = "uat-'+app+'"\nversion = "0.0.0"\nrequires-python = "==3.12.*"\ndependencies = '
    text+=json.dumps(pins,indent=2)+'\n[tool.uv]\nenvironments = ["sys_platform == \'linux\'"]\n'
    if app=='04-rl-toolkit':
        text+='[tool.uv.sources]\ntorch = {index = "pytorch-cpu"}\n[[tool.uv.index]]\nname = "pytorch-cpu"\nurl = "https://download.pytorch.org/whl/cpu"\nexplicit = true\n'
    (target/'pyproject.toml').write_text(text)
    (target/'installed.json').write_text(json.dumps(packages,indent=2))
    success=False
    for offline in [True,False]:
        label='offline' if offline else 'network';started=time.time()
        cmd=[str(root/'.local-tool/bin/uv'),'lock','--directory',str(target)]
        if offline:cmd+=['--offline']
        with (target/(label+'.log')).open('w') as log:
            r=subprocess.run(cmd,env=dict(os.environ,UV_CACHE_DIR=str(root/'.local-tool/uv-cache')),
                stdout=log,stderr=log,timeout=300)
        rows.append(dict(module=app,mode=label,argv=cmd,exit_code=r.returncode,seconds=time.time()-started))
        (out/'result.json').write_text(json.dumps(rows,indent=2));print(app,label,r.returncode,flush=True)
        if r.returncode==0:success=True;break
    assert success,app
