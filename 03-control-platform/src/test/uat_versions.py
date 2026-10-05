"""Identify actual launch artifacts for each UAT command; never capture secrets."""
import hashlib,json,subprocess
from pathlib import Path


def digest(path):
    with path.open('rb') as stream:return hashlib.file_digest(stream,'sha256').hexdigest()


def versions():
    result=dict(commit=subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip(),instances={})
    for name in ['a','b']:
        folder=Path('02-minecraft-runtime/data')/name
        state=json.loads((folder/'instance.json').read_text())
        result['instances'][name]={k:state.get(k) for k in ['world_uuid','incarnation','pid','port','composition','settings']}
        result['instances'][name]['jar_sha256']={p.name:digest(p) for p in (folder/'mods').glob('*.jar')}
    result['uncommitted_source_sha256']={}
    names=subprocess.check_output(['git','ls-files','--modified','--others','--exclude-standard'],text=True).splitlines()
    for name in names:
        p=Path(name)
        if p.is_file():result['uncommitted_source_sha256'][name]=digest(p)
    return result
