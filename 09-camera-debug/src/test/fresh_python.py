"""Install independent environments directly from the closing uv.lock files."""
import hashlib,json,os,shutil,subprocess


def python_build(root,target,out,run):
    uv=root/'.local-tool/bin/uv'
    apps={'01-contracts-sdk':'mc_contracts','03-control-platform':'mc_platform',
        '04-rl-toolkit':'mc_rl','05-mcp-gateway':'mc_mcp','06-camera-runtime':'mc_camera',
        '08-jev-adapter':'mc_jev','09-camera-debug':'mc_debug'}
    probe="import importlib.metadata as m,json;print(json.dumps(sorted((d.metadata['Name'],d.version) for d in m.distributions())))"
    norm=lambda rows:sorted((n.lower().replace('_','-'),v) for n,v in rows if not n.lower().startswith('mc-'))
    for app,module in apps.items():
        prior=root/'fan-out/uat20261006-run/closure/python'/app
        locked=target/'closing-locks'/app;locked.mkdir(parents=True,exist_ok=True)
        for name in ['pyproject.toml','uv.lock','installed.json']:shutil.copy2(prior/name,locked/name)
        before=(locked/'uv.lock').read_bytes()
        venv=target/app/'.local-tool-app/venv';python=venv/'bin/python'
        offline=[] if os.environ.get('MC_FRESH_NETWORK')=='1' else ['--offline']
        run(app+'-dependencies',[uv,'sync','--frozen',*offline,'--project',locked,
            '--no-install-project','--no-default-groups','--python','python3'],
            extra=dict(UV_PROJECT_ENVIRONMENT=str(venv)))
        actual=json.loads(subprocess.check_output([python,'-c',probe],text=True))
        assert norm(actual)==norm(json.loads((prior/'installed.json').read_text())),app
        assert (locked/'uv.lock').read_bytes()==before
        (out/(app+'-lock.json')).write_text(json.dumps(dict(status='PASS',
            lock_sha256=hashlib.sha256(before).hexdigest(),installed=actual),indent=2))
        projects=[target/'01-contracts-sdk'] if app=='01-contracts-sdk' else [target/'01-contracts-sdk',target/app]
        if app=='03-control-platform':projects.append(target/'09-camera-debug')
        local=[part for project in projects for part in ('-e',project)]
        run(app+'-install',[uv,'pip','install','--offline','--python',python,'--no-deps',*local])
        run(app+'-import',[python,'-c',f'import {module};print({module}.__file__)'])
    generated=target/'01-contracts-sdk/.local-tool-app/generated';generated.mkdir(exist_ok=True)
    run('protobuf',[target/'01-contracts-sdk/.local-tool-app/venv/bin/python','-m','grpc_tools.protoc',
        '-I',target/'01-contracts-sdk/src/main/proto','--python_out='+str(generated),
        '--grpc_python_out='+str(generated),target/'01-contracts-sdk/src/main/proto/mcwire/world.proto'])
