"""Join completed fresh experiments while preserving the failed first attempt."""
import gzip,json,sys,time
from pathlib import Path
from closure_common import ROOT,digest

fresh=(ROOT/sys.argv[1]).resolve();base=fresh/'evidence';lock=json.loads((ROOT/'versions.lock.json').read_text())
def read(name):
    p=base/name
    return json.load(gzip.open(p,'rt')) if p.suffix=='.gz' else json.loads(p.read_text())
first=read('closure/fresh-routes.json');native=read('closure/native-suite.json')
failures=[r for r in first['steps'] if r['exit_code']]
assert [r['label'] for r in failures]==['native-suite']
assert native['pass'] and len(native['commands'])==12
assert read('closure/monster-controls.json')['pass'] and read('render/object-rois.json')['pass']
env=read('training/env-checkers-cold.json');assert env['gymnasium'] and env['pettingzoo_parallel']
mcp=read('mcp/final-monster/result.json.gz');assert mcp['status']=='PASS'
timing=read('training/image-timing/result.json.gz');assert timing['pass']
assert timing['model_wait_tick_delta']==0 and len(timing['captures'])==4
command=max((base/'commands').glob('*-fresh-final-contracts.json'))
assert json.loads(command.read_text())['exit_code']==0
stop=max((base/'process').glob('stop-*.json'));stopped=json.loads(stop.read_text())
assert stopped['remaining_managed_processes']==stopped['occupied_test_ports']==0
sources=json.load(gzip.open(ROOT/'evidence/closure/sources.json.gz','rt'))
differences=[n for n,v in sources.items() if digest(fresh/n)!=v['sha256']]
assert not differences,differences
assert digest(fresh/lock['mod_jar']['path'])==lock['mod_jar']['sha256']
supplemental=['tools/test-env-checkers.py','tools/test-final-contracts.py','tools/test-texture-rois.py',
 'tools/post-fresh-controls.py','tools/test-control-cycle.py','tools/first-launch-continue.py',
 'client-browser/uat-monster.mjs','tools/test-image-timings.py','tools/capture_timing.py']
result={'evaluation_complete':True,'execution_checks_passed':True,'full_player_parity_passed':False,
 'source_commit':lock['source_commit'],'fresh_directory':str(fresh),'source_files_equal':len(sources),
 'initial_full_run_passed':False,'initial_failure':failures,'native_retest':native,
 'resolution':'Visually confirmed native first-launch welcome; clicked Continue; login and 12-command retry passed',
 'official_env_checkers':env,'final_monster_mcp':mcp['status'],
 'image_stage_timings':'evidence/training/image-timing/result.json.gz',
 'stop_evidence':str(stop.relative_to(fresh)),'stopped':stopped,
 'evaluation_sources':{p:digest(ROOT/p) for p in supplemental},'completed_at':time.time()}
for p in [base/'closure/fresh-result.json',ROOT/'evidence/closure/fresh-result.json']:
    p.write_text(json.dumps(result,indent=2))
print(json.dumps({'evaluation_complete':True,'source_files_equal':len(sources)}))
