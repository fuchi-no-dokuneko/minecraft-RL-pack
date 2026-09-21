import json
from pathlib import Path
import numpy as np
from PIL import Image
from mc_camera.frame_payload import pixels

out={}
for context in ('train-a','train-b'):
    folder=Path(f'06-camera-runtime/data/{context}/frames/delivered');matches=[]
    for path in folder.glob('*.rgb'):
        meta=json.loads(path.with_suffix('.json').read_text())
        if not meta.get('pixel_timing',{}).get('pixel_reference'):continue
        raw=np.frombuffer(pixels(path,meta),np.uint8).reshape(256,256,3)
        with Image.open(path.with_suffix('.png')) as image:reference=np.asarray(image.convert('RGB'))
        assert np.array_equal(raw,reference) and raw.std()>5
        matches.append(dict(frame_id=meta['frame_id'],tick=meta['tick'],world_uuid=meta['world_uuid'],
            source_width=meta['source_width'],source_height=meta['source_height'],equal_bytes=raw.size))
    assert matches,context
    out[context]=matches
Path('fan-out/raw-frame-reference-result.json').write_text(json.dumps(dict(status='PASS',contexts=out),indent=2))
print('NATIVE_RAW_RGB_EXACTLY_MATCHES_PNG_REFERENCE_PASS')
