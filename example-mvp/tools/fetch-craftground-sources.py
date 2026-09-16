"""Fetch a bounded source-only CraftGround checkout for review."""
import concurrent.futures as futures
import json
from pathlib import Path
import subprocess

meta=json.loads(Path('.local-tool/downloads/craftground-full-tree.json').read_text())
dest=Path('client-observer/.local-tool-app/review/craftground')
prefixes=('minecraft/mc121/src/','shared-java/','shared-native/gl-capture/',
          'shared/native-ipc/','src/craftground/')
suffixes={'.py','.kt','.java','.cpp','.h','.hpp','.c','.mm','.json','.toml','.gradle','.txt','.proto'}
names={'LICENSE','CMakeLists.txt','pyproject.toml','minecraft/mc121/build.gradle',
       'minecraft/mc121/gradle.properties','minecraft/mc121/settings.gradle'}
entries=[x['path'] for x in meta['tree'] if x['type']=='blob' and
  (x['path'] in names or (x['path'].startswith(prefixes) and Path(x['path']).suffix in suffixes))]
def fetch(name):
    out=dest/name;out.parent.mkdir(parents=True,exist_ok=True)
    result=subprocess.run(['curl','-4','-fLsS','--max-time','40',
      f"https://raw.githubusercontent.com/yhs0602/CraftGround/{meta['sha']}/{name}",'-o',str(out)],capture_output=True)
    return name,result.returncode
with futures.ThreadPoolExecutor(max_workers=6) as pool:
    results=list(pool.map(fetch,entries))
result={'commit':meta['sha'],'source_files':len(results),
 'failed':[name for name,code in results if code],
 'excluded':['precompiled libtorch_cpu_minimal.a','Gradle wrapper JARs','figures','paper'],
 'upstream_code_executed':False,'review_status':'pending'}
Path('evidence/review').mkdir(exist_ok=True)
Path('evidence/review/craftground-extraction.json').write_text(json.dumps(result,indent=2))
print(json.dumps(result))
