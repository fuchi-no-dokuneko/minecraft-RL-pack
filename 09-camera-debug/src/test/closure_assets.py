"""Hash source assets and actual launch files, excluding private world contents."""
import hashlib,subprocess
from pathlib import Path


def sha(path):
    with path.open('rb') as stream:return hashlib.file_digest(stream,'sha256').hexdigest()


def inventory(root):
    names=subprocess.check_output(['git','ls-files','--cached','--others','--exclude-standard','-z'],cwd=root).decode().split('\0')
    sources={};assets={}
    for name in sorted(set(filter(None,names))):
        parts=Path(name).parts
        if parts[0] in {'example-mvp','dev-log','fan-in','fan-out'}:continue
        if len(parts)>1 and parts[1]=='data':continue
        path=root/name
        if not path.is_file():continue
        sources[name]=sha(path)
        if 'resources' in parts or 'config' in parts:assets[name]=sources[name]
    jars={}
    for app in ('02-minecraft-runtime','06-camera-runtime','09-camera-debug'):
        for path in (root/app/'build/libs').glob('*.jar'):jars[str(path.relative_to(root))]=sha(path)
    for name in ('a','b'):
        for path in (root/'02-minecraft-runtime/data'/name/'mods').glob('*.jar'):
            jars[str(path.relative_to(root))]=sha(path)
    tools={}
    for name in ('02-minecraft-runtime/.local-tool-app/fabric-server.jar',
                 '02-minecraft-runtime/gradle/wrapper/gradle-wrapper.jar',
                 '06-camera-runtime/gradle/wrapper/gradle-wrapper.jar'):
        path=root/name
        if path.is_file():tools[name]=sha(path)
    return dict(source_sha256=sources,asset_sha256=assets,jar_sha256=jars,tool_sha256=tools)
