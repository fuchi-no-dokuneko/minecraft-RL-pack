import json
from pathlib import Path
from reset_probe import ResetProbe
from chunk_probe import restart,measure

other=ResetProbe('b','chunk-isolation-trace');out={'profiles':[]}
path=Path('fan-out/chunk-settings-result.json')
try:
    other.call('Reset',dict(scene='castle_smoke'));other.call('SetConfig',dict(mode='SPRINT'))
    for distance in (2,4):
        boot=restart('a',distance,other);sample=measure('a',distance)
        out['profiles'].append(dict(distance=distance,boot=boot,measurement=sample))
        spec=dict(name='a',port=25565,composition=boot['start']['composition'],view_distance=distance,simulation_distance=distance)
        response=other.client.http.post('/api/instances',json=spec);response.raise_for_status()
        assert response.json()['pid']==boot['start']['pid']
        response=other.client.http.post('/api/instances',json=dict(spec,view_distance=distance+1))
        assert response.status_code==409 and response.json()['code']=='BUSY'
        out['profiles'][-1]['running_change_rejected']=response.json()
        print('NATIVE_CHUNK_PROFILE',distance,'PASS',flush=True)
    out['invalid']=[]
    for invalid in (1,33,-1,2.5,True):
        response=other.client.http.post('/api/instances',json=dict(spec,view_distance=invalid))
        assert response.status_code==422
        out['invalid'].append(dict(input=invalid,result=response.json()))
    out.update(status='PASS',max_concurrent_worlds=2)
except Exception as error:out.update(status='FAIL',error=repr(error));raise
finally:path.write_text(json.dumps(out,indent=2));other.close()
