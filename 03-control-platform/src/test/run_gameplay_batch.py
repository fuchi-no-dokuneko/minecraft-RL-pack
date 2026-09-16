import argparse
from datetime import datetime,timezone
import json,os,subprocess,time
from pathlib import Path

CASES={
    'builtin-witch':('03-control-platform','live_builtin_witch.py'),
    'builtin-revival':('03-control-platform','live_builtin_eligibility.py'),
    'revive':('03-control-platform','live_revive.py'),
    'revive-blocked':('03-control-platform','live_revive_blocked.py'),
    'potions':('03-control-platform','live_potions.py'),
    'command-group':('03-control-platform','live_command_group.py'),
    'command-override':('03-control-platform','live_command_override.py'),
    'monster-attributes':('03-control-platform','live_monster_attributes.py'),
    'night-attributes':('03-control-platform','live_night_attributes.py'),
    'night-melee':('03-control-platform','live_night_melee.py'),
    'lava-damage':('03-control-platform','live_lava_damage.py'),
    'summon-weights':('03-control-platform','live_summon_weights.py'),
    'soul-boundaries':('03-control-platform','live_soul_boundaries.py'),
    'soul-water':('03-control-platform','live_soul_water.py'),
    'witch-self':('03-control-platform','live_witch_self.py'),
    'mcp-witch-self':('05-mcp-gateway','live_witch_self_tool.py'),
}


def main():
    parser=argparse.ArgumentParser(description='Run native world B cases; each case resets that world.')
    parser.add_argument('--case',action='append',choices=CASES)
    parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args();root=Path(__file__).resolve().parents[3]
    args.output.mkdir(parents=True,exist_ok=True)
    report=dict(started_at=datetime.now(timezone.utc).isoformat(),world='b',cases=[])
    env=dict(os.environ,PYTHONPATH=str(root/'03-control-platform/src/test'))
    for name in args.case or CASES:
        app,script=CASES[name]
        command=[str(root/app/'.local-tool-app/venv/bin/python'),str(root/app/'src/test'/script)]
        log=args.output/(name+'.log');started=time.monotonic();reason=''
        print('START',name,flush=True)
        with log.open('w') as output:
            try:code=subprocess.run(command,cwd=root,env=env,stdout=output,stderr=subprocess.STDOUT,timeout=300).returncode
            except subprocess.TimeoutExpired:
                code=124;reason='Timed out; wait for the expired test lease';time.sleep(6)
        report['cases'].append(dict(case=name,command=command,exit_code=code,
            status='PASS' if code==0 else 'FAIL',seconds=time.monotonic()-started,log=str(log),reason=reason))
        (args.output/'result.json').write_text(json.dumps(report,indent=2))
        print('PASS' if code==0 else 'FAIL',name,flush=True)
    raise SystemExit(int(any(row['status']!='PASS' for row in report['cases'])))


if __name__=='__main__':main()
