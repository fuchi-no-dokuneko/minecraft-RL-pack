import os,platform,subprocess,time
from closure_common import ROOT,save

commands={
 'kernel':['uname','-a'],'ubuntu':['lsb_release','-a'],
 'system_packages':['dpkg-query','-W','-f=${binary:Package}\t${Version}\n'],
 'gpu':['lspci','-k'],'java':[str(ROOT/'.local-tool/jdk/bin/java'),'-version'],
 'uv':[str(ROOT/'.local-tool/bin/uv'),'--version'],
 'python':[str(ROOT/'server/.local-tool-app/venv/bin/python'),'--version'],
 'gradle':['./tools/build-mod.sh','--offline','--version'],
 'git':['git','--version'],'chrome':['/usr/bin/google-chrome','--version'],
 'node':['node','--version'],'cxx':['c++','--version'],
 'python_dependencies':[str(ROOT/'.local-tool/bin/uv'),'pip','freeze','--python',str(ROOT/'server/.local-tool-app/venv/bin/python')]}
results={}
for name,args in commands.items():
    r=subprocess.run(args,cwd=ROOT,text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,timeout=60)
    results[name]={'command':args,'exit_code':r.returncode,'output':r.stdout}
result={'captured_at':time.time(),'uid':os.getuid(),'platform':platform.uname()._asdict(),
 'commands':results,'system_changes_by_agent':False,'sudo_calls':0,'docker_calls':0}
print(save('platform.json.gz',result))
assert all(r['exit_code']==0 for r in results.values()),results
