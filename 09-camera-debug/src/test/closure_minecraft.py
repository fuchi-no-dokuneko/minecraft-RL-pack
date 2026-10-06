"""Lock the actual Mojang distributions and downloaded native client assets."""
import hashlib,json
from pathlib import Path


def hashes(path,expected=None):
    a=hashlib.sha1();b=hashlib.sha256();size=0
    with path.open('rb') as stream:
        while chunk:=stream.read(1024*1024):
            a.update(chunk);b.update(chunk);size+=len(chunk)
    row=dict(bytes=size,sha1=a.hexdigest(),sha256=b.hexdigest())
    if expected:
        assert row['sha1']==expected['sha1'] and size==expected['size'],str(path)
    return row


def write(root,out):
    cache=root/'.local-tool/gradle-cache/caches/fabric-loom'
    version=cache/'1.21.1/mojang_minecraft_info.json'
    info=json.loads(version.read_text());index=cache/'assets/indexes/1.21.1-17.json'
    result=dict(version=info['id'],version_manifest=hashes(version),
        asset_index=hashes(index,info['assetIndex']),distributions={},objects={},assets={})
    for name in ['client','server']:
        path=version.parent/f'minecraft-{name}.jar'
        result['distributions'][name]=dict(path=str(path.relative_to(root)),
            **hashes(path,info['downloads'][name]))
    for name,value in json.loads(index.read_text())['objects'].items():
        key=value['hash'];result['assets'][name]=key
        if key not in result['objects']:
            path=cache/'assets/objects'/key[:2]/key
            result['objects'][key]=hashes(path,dict(sha1=key,size=value['size']))
    result['status']='PASS';target=out/'minecraft-assets.lock.json'
    target.write_text(json.dumps(result,indent=2))
    return dict(path=str(target.relative_to(root)),**hashes(target),
        version=info['id'],asset_names=len(result['assets']),unique_objects=len(result['objects']))


if __name__=='__main__':
    root=Path.cwd();print(json.dumps(write(root,root/'fan-out/uat20261006-run/closure')))
