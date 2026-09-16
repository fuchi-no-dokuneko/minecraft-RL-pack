"""Fetch exact lockfile tarballs over IPv4 and validate npm integrity before caching."""
import base64,hashlib,json,os,subprocess
from pathlib import Path
from lab.paths import ROOT

app=ROOT/'client-browser/.local-tool-app';downloads=app/'downloads';downloads.mkdir(exist_ok=True)
cache=app/'npm-cache';lock=json.loads((ROOT/'client-browser/package-lock.json').read_text())
for name,package in lock['packages'].items():
    if not name or ('os' in package and 'linux' not in package['os']):continue
    path=downloads/(name.replace('/','_')+'.tgz')
    algorithm,expected=package['integrity'].split('-',1)
    def valid():
        return path.exists() and base64.b64encode(hashlib.new(algorithm,path.read_bytes()).digest()).decode()==expected
    if not valid():subprocess.run(['curl','-4','-fLsS','--max-time','120',package['resolved'],'-o',str(path)],check=True)
    assert valid(),'NPM_INTEGRITY_MISMATCH:'+name
    subprocess.run(['npm','cache','add','--offline','--cache',str(cache),str(path)],check=True)
    print(json.dumps({'package':name,'version':package['version'],'integrity_verified':True}),flush=True)
