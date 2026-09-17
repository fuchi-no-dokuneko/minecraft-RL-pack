import json
from pathlib import Path


def validate(rows):
    assert [r['tick'] for r in rows]==list(range(101))
    def block(row,circuit,x):return next(b for b in row['circuits'][circuit] if b['position'][0]==x)
    for name in ('lamp','repeater','comparator','observer'):
        values={block(r,name,-10)['state']['properties']['lit'] for r in rows}
        assert values=={'true','false'},(name,values)
    outputs={block(r,'comparator',-11)['comparator_output'] for r in rows}
    assert {0,1,15}<=outputs,outputs
    for name in ('piston','sticky_piston'):
        states={block(r,name,-10)['state']['properties'].get('extended') for r in rows}
        states.discard(None)  # The native base becomes moving_piston while retracting.
        assert states=={'true','false'},(name,states)
        assert any(block(r,name,-9)['state']['block']=='minecraft:moving_piston' for r in rows)
    assert block(rows[-1],'piston',-8)['state']['block']=='minecraft:stone'
    assert block(rows[-1],'sticky_piston',-9)['state']['block']=='minecraft:stone'
    assert sum(len(r['events']) for r in rows)>30
    assert any(r['scheduled'] for r in rows)


def compare(root):
    baseline=None;report=[]
    for mode in ('vanilla','play','sprint'):
        folder=root/'fan-out'/('redstone-'+mode)
        for cycle in range(3):
            rows=[json.loads(line) for line in (folder/f'trace-{cycle}.jsonl').read_text().splitlines()]
            validate(rows)
            if baseline is None:baseline=rows
            for expected,actual in zip(baseline,rows):
                if expected!=actual:
                    path=root/'fan-out/redstone-difference.json'
                    path.write_text(json.dumps(dict(mode=mode,cycle=cycle,tick=actual['tick'],
                        expected=expected,actual=actual),indent=2))
                    raise AssertionError(('REDSTONE_DIFFERENCE',mode,cycle,actual['tick']))
            report.append(dict(mode=mode,cycle=cycle,ticks=100,events=sum(len(r['events']) for r in rows),status='PASS'))
    (root/'fan-out/redstone-result.json').write_text(json.dumps(report,indent=2))
    print('NATIVE_REFERENCE_PLAY_SPRINT_REDSTONE_3_REPLAYS_PASS',flush=True)
