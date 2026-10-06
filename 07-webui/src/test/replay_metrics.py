"""Restore recorded real training samples after a platform-restart UAT."""
import hashlib,json,sys
from pathlib import Path
from mc_contracts.client import Client

source=Path(sys.argv[1]);data=source.read_bytes();client=Client();accepted=[]
try:
    for line in data.splitlines():
        row=json.loads(line)
        sample=row.get('result',{}).get('sample')
        if sample is None:continue
        response=client.http.post('/api/training/metrics',json=sample)
        response.raise_for_status()
        assert response.json()['sample']==sample
        accepted.append(sample['sequence'])
    assert accepted and sample['status']=='COMPLETED'
    proof=dict(status='PASS',source=str(source),sha256=hashlib.sha256(data).hexdigest(),
        sequences=accepted,job_id=sample['job_id'],reason='Platform-restart UAT clears in-memory metrics; replay original samples unchanged.')
    Path('fan-out/metrics-republication.json').write_text(json.dumps(proof,indent=2))
    print('RECORDED_METRICS_REPUBLISHED',len(accepted))
finally:client.close()
