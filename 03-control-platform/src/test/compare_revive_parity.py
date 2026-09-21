import json,math,sys
from pathlib import Path

data={source:json.loads(Path('fan-out/'+source+'-revive-parity-result.json').read_text())
    for source in (sys.argv[1:] or ['native','gym','mcp'])}
out=dict(cases=[])
for source,value in data.items():assert value['status']=='PASS',source
for index in range(2):
    expected=data['native']['cases'][index]['summary'];errors={}
    for source,value in data.items():
        actual=value['cases'][index]['summary']
        for key in expected:
            if key!='hit_position':assert expected[key]==actual[key],(source,key,expected,actual)
        error=math.dist(expected['hit_position'],actual['hit_position']);assert error<=1e-6,(source,error)
        errors[source]=error
        events=value['cases'][index]['events'];frames=[e['payload']['frame'] for e in events if e['event_type']=='ACTOR_ACTION']
        assert frames and frames[0]['operation']==next(e['payload']['frame']['operation']
            for e in data['native']['cases'][index]['events'] if e['event_type']=='ACTOR_ACTION')
    out['cases'].append(dict(expected=expected,position_errors=errors))
out['status']='PASS';Path('fan-out/revive-source-parity-result.json').write_text(json.dumps(out,indent=2))
print(len(data),'NATIVE_CONTROL_SOURCES_REVIVE_PARITY_PASS')
