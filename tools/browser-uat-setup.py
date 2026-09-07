import json
from lab.rpc import Client
c=Client();records=[c.call('InitScenario')]
for q in [{'op':'materials'},{'op':'actor','actor_id':'human','x':0,'z':4}]:records.append(c.call('Fixture',data=q))
records.append(c.call('Step',ticks=3,expected_tick=records[0]['tick']))
assert all(r['ok'] for r in records);print(json.dumps(records));c.close()
