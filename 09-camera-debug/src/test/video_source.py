"""Validate the selected native frames and preserve their identity sidecar."""
import json
from debug_probe import MEDIA


def source(row):
    folder=MEDIA/'recordings'/row['clip']
    proof=folder/'game-evidence.json'
    if proof.exists():assert json.loads(proof.read_text())['status']=='PASS'
    meta=json.loads((folder/'recording.json').read_text())
    frames=[json.loads(line) for line in (folder/'frames.jsonl').read_text().splitlines()]
    assert meta['exit_code']==0 and not meta['error']
    assert len(frames)==meta['frames'] and (meta['width'],meta['height'])==(1920,1080)
    start=row.get('start_frame',0);end=row.get('end_frame',len(frames))
    assert 0<=start<end<=len(frames)
    selected=frames[start:end];ready=0
    for index,frame in enumerate(selected,start):
        assert frame['frame_index']==index and frame['code']=='OK' and frame['camera_id']=='uat'
        if index:assert frame['captured_ns']>frames[index-1]['captured_ns']
        debug=frame.get('debug') or {}
        if debug:assert debug.get('enabled'),('Debug disabled',row['clip'],index)
        if debug.get('status')=='SNAPSHOT READY':
            assert all(frame[k]==debug[k] for k in ['world_uuid','incarnation','episode_id','tick','view_seq'])
            assert debug['lines'];ready+=1
    assert ready>0
    detail=dict(source=str(folder/'raw.mp4'),frames=str(folder/'frames.jsonl'),
        start_frame=start,end_frame=end,source_seconds=len(selected)/meta['fps'],
        capture_wall_seconds=(selected[-1]['captured_ns']-selected[0]['captured_ns'])/1e9,
        debug_ready_frames=ready,debug_unmatched_frames=len(selected)-ready,
        retained_frames=len(selected),reported_dropped=meta.get('dropped'),
        worlds=sorted({f['world_uuid'] for f in selected}),
        episodes=sorted({f['episode_id'] for f in selected}),fps=meta['fps'])
    return detail
